"""Ежемесячная собираемость платежей «ЭнергоСбыта»."""

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import clickhouse_connect
from airflow.exceptions import AirflowException
from airflow.sdk import dag, get_current_context, task
from airflow.sdk.bases.hook import BaseHook

MOSCOW = ZoneInfo("Europe/Moscow")

ORPHANS = """
    FROM energosbyt.fact_payments_dist
    WHERE toStartOfMonth(invoice_deadline) = addMonths({month:Date}, 1)
      AND (realty_id, invoice_deadline) GLOBAL NOT IN (
          SELECT realty_id, deadline FROM energosbyt.fact_invoice_dist
          WHERE toStartOfMonth(deadline) = addMonths({month:Date}, 1)
      )
"""


def ch_client():
    conn = BaseHook.get_connection("energosbyt_ch")
    return clickhouse_connect.get_client(
        host=conn.host, port=conn.port, username=conn.login,
        password=conn.password or "", database=conn.schema,
        settings={"distributed_foreground_insert": 1, "insert_quorum": 2},
    )


def drop_partition(client, table, month):
    partition = month.strftime("%Y%m")
    client.command(
        f"ALTER TABLE {table} ON CLUSTER energosbyt DROP PARTITION {partition}",
        settings={"alter_sync": 2},
    )


@dag(
    dag_id="energosbyt_billing",
    schedule="0 3 11 * *",
    start_date=datetime(2023, 11, 1, tzinfo=MOSCOW),
    catchup=False,
    is_paused_upon_creation=False,
    max_active_runs=1,
    default_args={"retries": 2, "retry_delay": timedelta(seconds=15)},
)
def energosbyt_billing():
    @task
    def refresh_billing_month():
        start = get_current_context()["data_interval_start"].astimezone(MOSCOW)
        month = start.date().replace(day=1)
        with ch_client() as client:
            drop_partition(client, "mart_billing", month)
            # Сначала складываем части оплаты, чтобы не умножать сумму счёта.
            client.command("""
                INSERT INTO mart_billing_dist
                SELECT {month:Date}, i.realty_id, r.address,
                       sum(i.price) AS charged, sum(p.amount) AS paid,
                       toInt64(charged) - toInt64(paid)
                FROM energosbyt.fact_invoice_dist AS i
                GLOBAL INNER JOIN energosbyt.dim_realty_dist AS r ON r.id = i.realty_id
                GLOBAL LEFT JOIN (
                    SELECT realty_id, invoice_deadline, sum(price) AS amount
                    FROM energosbyt.fact_payments_dist
                    WHERE toStartOfMonth(invoice_deadline) = addMonths({month:Date}, 1)
                    GROUP BY realty_id, invoice_deadline
                ) AS p ON p.realty_id = i.realty_id AND p.invoice_deadline = i.deadline
                WHERE toStartOfMonth(i.deadline) = addMonths({month:Date}, 1)
                GROUP BY i.realty_id, r.address
            """, parameters={"month": month})
        return month.isoformat()

    @task
    def validate_billing(month):
        params = {"month": month}
        with ch_client() as client:
            expected = client.query("""
                SELECT count(), sum(price) FROM energosbyt.fact_invoice_dist
                WHERE toStartOfMonth(deadline) = addMonths({month:Date}, 1)
            """, parameters=params).first_row
            rows, charged, paid = client.query("""
                SELECT count(), sum(charged), sum(paid) FROM mart_billing_dist
                WHERE billing_month = {month:Date}
            """, parameters=params).first_row
            if (rows, charged) != tuple(expected):
                raise AirflowException(
                    f"{month}: (строк, начислено) в витрине {(rows, charged)}, в счетах {expected}"
                )
            orphans = client.query("SELECT count() " + ORPHANS, parameters=params).first_row[0]
        return {"month": month, "charged": charged, "paid": paid, "orphans": orphans}

    @task.branch
    def pick_path(report):
        return "quarantine" if report["orphans"] else "publish"

    @task
    def quarantine(report):
        with ch_client() as client:
            month = datetime.fromisoformat(report["month"])
            drop_partition(client, "bad_payments", month)
            client.command(
                "INSERT INTO bad_payments_dist SELECT realty_id, user_id, price, "
                "invoice_deadline, created_at, now() " + ORPHANS,
                parameters={"month": report["month"]},
            )
        return report

    @task
    def publish(report):
        print(f"Витрина месяца {report['month']} опубликована")
        return report

    @task(trigger_rule="none_failed_min_one_success")
    def summary():
        ti = get_current_context()["ti"]
        report = ti.xcom_pull(task_ids="publish") or ti.xcom_pull(task_ids="quarantine")
        print("Месяц {month}, начислено {charged}, собрано {paid}, сирот {orphans}".format(**report))

    report = validate_billing(refresh_billing_month())
    pick_path(report) >> [quarantine(report), publish(report)] >> summary()


energosbyt_billing()
