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

Проект содержит 2 smoke-теста и 4 регрессионные проверки; используются Pytest, Selenium и Page Object Model. Скриншоты падений автоматически сохраняются в `artifacts/screenshots/`.

### Результаты CI

[Первый подтверждённый прогон](https://github.com/LediDi060/qa-tour-testing/actions/runs/48166500425): сервис и шлюз успешно запущены в Docker, **2 smoke-теста пройдены, 4 теста на дефекты упали**, ошибок настройки окружения в JUnit нет. Это ожидаемый красный статус для задания. В шаге Actions «qa-test-evidence» доступны отчёт `junit.xml` и четыре скриншота.

## Найденные дефекты

| № | Сценарий | GitHub Issue | Автотест |
|---|---|---|---|
| 1 | Отклонённая карта отображается как успешная оплата | [#1](https://github.com/LediDi060/qa-tour-testing/issues/1) | `test_declined_payment_must_show_bank_refusal` |
| 2 | Месяц действия карты `00` принимается | [#2](https://github.com/LediDi060/qa-tour-testing/issues/2) | `test_month_zero_must_show_validation_error` |
| 3 | Владелец карты из цифр принимается | [#3](https://github.com/LediDi060/qa-tour-testing/issues/3) | `test_numeric_holder_must_show_validation_error` |
| 4 | Пустой CVC вызывает ошибку заполненного владельца | [#4](https://github.com/LediDi060/qa-tour-testing/issues/4) | `test_blank_cvc_must_not_mark_valid_holder_as_invalid` |

- [Чек-лист ручного тестирования](docs/manual-test-checklist.md)
- [Отчёт о проверке](docs/verification.md)
- [GitHub Actions](https://github.com/LediDi060/qa-tour-testing/actions)
- [Скриншоты тестов](https://github.com/LediDi060/qa-tour-testing/tree/evidence/screenshots)

## CI/CD

Workflow `.github/workflows/ci.yml` запускается на push в main, а также на pull request и вручную. Он собирает Docker-окружение, дожидается ответа приложения, запускает Selenium, сохраняет JUnit/XML и скриншоты в артефакт и публикует изображения в отдельную ветку `evidence` для иллюстраций Issues. Статус `failed` вызван четырьмя проверками известных дефектов.
