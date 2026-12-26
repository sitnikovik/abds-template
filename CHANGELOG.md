# Changelog

Все значимые изменения в этом проекте будут документированы в этом файле.

Формат основан на [Keep a Changelog](https://keepachangelog.com/ru/1.0.0/),
и этот проект придерживается [Semantic Versioning](https://semver.org/lang/ru/).

## [v1.1.0] - 2026-12-26

### Добавлено

- Поддержка курсовой работы наравне с лабораторными
- CI-воркфлоу `Term Logging` (`.github/workflows/term.logging.yml`):
читает тему из `.termrc` и вызывает проверку курсовой в репозитории курса
- Скрипт определения типа сдачи [.github/scripts/submission_kind.sh](.github/scripts/submission_kind.sh):
`.termrc` имеет приоритет над `.labrc`, поддерживается `TERM=logging`
- Раздел «Курсовая работа» в `CONTRIBUTING.md`: сдача через `.termrc` одним финальным Pull Request
- Ссылка на задание курсовой, бейдж `term` и выбор статус-чека в защите ветки
по типу работы (`autograder` — лабораторные, `term_logging` — курсовая) в `README.md`

### Изменено

- Лабораторные проверки ограждены типом сдачи: `energosbyt.lab.yml`
запускается только при `.labrc`

### Исправлено

- Бейдж `labs` в `README.md` ссылался на несуществующий воркфлоу
`energosbyt.energosbyt.lab.yml` (двойной префикс)

## [v1.0.0] - 2026-10-30

### Добавлено

- CI-воркфлоу `Energosbyt Labs` для автоматической проверки
лабораторных работ (`.github/workflows/energosbyt.lab.yml`)
и скрипт определения номера лабораторной работы из `.labrc` [.github/scripts/lab_number.sh](.github/scripts/lab_number.sh)
- Файл `.gitignore`
- Файл `.labrc` с номером проверяемой лабораторной работы
- Файл `.env.local` с переменными окружения для Docker Compose
- Файл `CODEOWNERS` с назначением владельца кода
- `Makefile` с командами управления сервисами: `run`, `rund`, `services`, `stop`, `clean`
- `CONTRIBUTING.md` с требованиями к структуре проекта, процессу разработки и проверки
- Инструкция по настройке репозитория в `README.md`: защита мастер-ветки, добавление коллабораторов
