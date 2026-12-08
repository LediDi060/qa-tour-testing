# AQA Shop — тестирование покупки тура

Проверка двух способов покупки тура: оплата картой (Payment Gate) и покупка в кредит (Credit Gate).

## Запуск

Нужны Docker Compose v2, Python 3.11+ и Google Chrome.

1. `docker compose up -d --build`
2. `python scripts/wait_for_app.py`
3. `python -m pip install -r requirements.txt`
4. `pytest -v`

Адрес приложения: http://localhost:8080. Остановка: `docker compose down -v`.

Исходный `aqa-shop.jar` загружается во время сборки Docker из учебного репозитория `netology-code/qa-diploma` с проверкой SHA-256. В код приложения изменения не вносятся.

## Тестовые данные

- `4444 4444 4444 4441` — `APPROVED`
- `4444 4444 4444 4442` — `DECLINED`

Для остальных полей: месяц `12`, будущий год, владелец `Ivan Ivanov`, CVC `123`.

## Тестирование

```bash
pytest -m smoke -v
pytest -m defect -v
HEADLESS=0 pytest -v
```

Проект содержит 2 smoke-теста и 4 регрессионные проверки: отказ банка, месяц 00, владелец из цифр, ошибочное сообщение у владельца при пустом CVC. Используются Pytest, Selenium и Page Object Model. Скриншоты падений автоматически попадают в `artifacts/screenshots/`.

## Документация и дефекты

- [Чек-лист](docs/manual-test-checklist.md)
- [Проверка исходных материалов и ограничения](docs/verification.md)
- [Issues](https://github.com/LediDi060/qa-tour-testing/issues) — отчёты о дефектах (статус воспроизведения указывается в каждом отчёте)
- [GitHub Actions](https://github.com/LediDi060/qa-tour-testing/actions) — CI при каждом push

`ci.yml` поднимает контейнеры, дожидается ответа приложения, запускает браузерные тесты и сохраняет JUnit/XML и скриншоты как артефакт. Наличие красной сборки подтверждается только выполненным прогоном GitHub Actions.
