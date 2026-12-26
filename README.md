# Лабораторный проект

[![labs](https://github.com/{your_username}/{your_repo}/actions/workflows/energosbyt.lab.yml/badge.svg)](https://github.com/{your_username}/{your_repo}/actions/workflows/energosbyt.lab.yml)
[![term](https://github.com/{your_username}/{your_repo}/actions/workflows/term.logging.yml/badge.svg)](https://github.com/{your_username}/{your_repo}/actions/workflows/term.logging.yml)

Backend-сервис вымышленной ЖКХ-компании для практики по курсу «Архитектура систем обработки больших данных».

## С чего начать

1. **‼️ Настройте репозиторий** — проведите обязательную настройку контрибьюторов и защиты ветки (см. ниже)
2. **[Лабораторные работы](https://github.com/sitnikovik/abds/tree/master/lab)** — технические задания для каждой лабораторной работы
3. **[Курсовая работа](https://github.com/sitnikovik/abds/tree/master/term/logging)** — техническое задание курсовой работы
4. **[CONTRIBUTING.md](CONTRIBUTING.md)** — требования к структуре проекта, процесс разработки и проверки
5. **[Документация курса](https://github.com/sitnikovik/abds)** — методические материалы и дополнительные ресурсы

> [!IMPORTANT]
> Поменяйте `{your_username}` и `{your_repo}` в badge'ах на ваши имя пользователя и название репозитория.

## Настройка репозитория

### Защита основной ветки

После создания репозитория из шаблона **обязательно настройте правила защиты для ветки `main`**:

1. Откройте **Settings** → **Branches** → **Add classic branch protection rule**
2. В поле **Branch name pattern** укажите: `main`
3. Включите следующие опции:
   - **Require a pull request before merging**
     - Require approvals: **1** — требует минимум одного одобрения перед слиянием
   - ***Require status checks to pass before merging***
     - Выберите статус-чек в зависимости от типа сдаваемой работы
       (имя чека совпадает с именем job в workflow шаблона):
       - *"autograder"* — для лабораторных работ
       - *"term_logging"* — для курсовой работы
     - Начали сдавать курсовую — поменяйте требуемый статус-чек на *"term_logging"*
     - ***Require branches to be up to date before merging*** (рекомендуется) —
     требует, чтобы ветка PR была синхронизирована с последними изменениями из основной ветки перед слиянием
   - ***Do not allow bypassing the above settings*** — запрещает обход настроек защиты ветки
4. Нажмите **Create** или **Save changes**

> ⚠️ **Важно:** Без этих настроек автоматические проверки не будут блокировать PR с ошибками.

### Добавление коллабораторов

Чтобы преподаватели могли проводить код-ревью:

1. Откройте **Settings** → **Collaborators**
2. Нажмите **Add people**
3. Добавьте всех, кто есть в списке ревьюеров в файле [CODEOWNERS](CODEOWNERS)
4. Выберите роль: **Write** (или выше), иначе ревьюер не сможет одобрить PR

## Помощь

Возникли вопросы? → [@sitnikovik](https://t.me/sitnikovik)
