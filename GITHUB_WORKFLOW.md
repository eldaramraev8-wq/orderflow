# GitHub workflow для экзамена

Создайте пустой репозиторий GitHub и отправьте в него проект. Не загружайте всю работу одним коммитом: преподаватель требует исходную v1 и историю Pull Requests.

## Issues

Создайте три Issues с такими названиями:

1. `Refactor monolithic legacy service into modules`
2. `Add pytest coverage for order business logic`
3. `Configure Ruff, GitHub Actions and pre-commit`

## Pull Requests

Для каждой Issue:

1. Создайте отдельную ветку от `main`.
2. Выполните относящиеся к задаче изменения.
3. Запустите `ruff check .`, `ruff format --check .` и `pytest -q`.
4. Отправьте ветку в GitHub и откройте Pull Request в `main`.
5. Дождитесь успешного GitHub Actions и выполните Merge.

В описании PR укажите `Closes #номер`.

## Важное условие

Реальные Issues и Pull Requests создаются только на GitHub. Наличие локальных файлов или коммитов не заменяет историю PR в удалённом репозитории.
