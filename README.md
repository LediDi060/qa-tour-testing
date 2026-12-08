# AQA Shop — тестирование покупки тура

[![UI regression](https://github.com/LediDi060/qa-tour-testing/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/LediDi060/qa-tour-testing/actions/workflows/ci.yml)

Проект проверки веб-сервиса покупки тура: оплата дебетовой картой (Payment Gate) и покупка в кредит (Credit Gate). Включает ручные сценарии, отчёты о дефектах, автотесты и запуск в GitHub Actions.

## Требования

- Docker Compose v2 (Docker Engine или Docker Desktop);
- Python 3.11+;
- Google Chrome;
- свободные порты `8080`, `9999` и `3306`.

## Запуск приложения

```bash
docker compose up -d --build
python scripts/wait_for_app.py
```

Приложение доступно по адресу http://localhost:8080. Docker Compose поднимает MySQL 8, эмулятор банковского шлюза на Node.js и Java-приложение. `aqa-shop.jar` загружается при сборке из учебного репозитория `netology-code/qa-diploma` с проверкой SHA-256 исходного архива задания, без изменения самого приложения.

Для просмотра журналов: `docker compose logs -f`. Для остановки: `docker compose down -v`.

## Запуск автотестов

```bash
python -m pip install -r requirements.txt
pytest -v
```

Дополнительные варианты:

```bash
pytest -m smoke -v
pytest -m defect -v
HEADLESS=0 pytest -v
pytest -v --junitxml=artifacts/junit.xml
```

Адрес приложения при необходимости задаётся переменной `BASE_URL` (по умолчанию `http://localhost:8080`). В обычном режиме Chrome запускается без интерфейса; `HEADLESS=0` включает окно браузера. Скриншоты падений сохраняются в `artifacts/screenshots/`.

### Данные для проверок

| Номер карты | Статус эмулятора |
| --- | --- |
| `4444 4444 4444 4441` | `APPROVED` |
| `4444 4444 4444 4442` | `DECLINED` |

Остальные корректные значения: месяц `12`, следующий календарный год (две цифры), владелец `Ivan Ivanov`, CVC `123`.

## Результаты тестирования

[Проверенный прогон GitHub Actions](https://github.com/LediDi060/qa-tour-testing/actions/runs/48173683975) — **6 тестов: 2 passed, 4 failed**. Все четыре падения — `AssertionError`, явно показывающие неверное поведение приложения. Сборка должна быть красной, поскольку исправления обнаруженных дефектов в приложение не вносились.

Используются Pytest, Selenium WebDriver, Page Object Model и явные ожидания WebDriverWait. Поля ищутся по стабильным классам CSS-компонентов с проверкой подписи. Тесты не используют `xfail` и не создают искусственные ошибки.

## Баг-репорты

| № | Сценарий | GitHub Issue | Автотест |
| --- | --- | --- | --- |
| 1 | Банк вернул `DECLINED`, но интерфейс показывает успех | [#1](https://github.com/LediDi060/qa-tour-testing/issues/1) | `test_declined_payment_must_show_bank_refusal` |
| 2 | Месяц действия карты `00` не отклоняется | [#2](https://github.com/LediDi060/qa-tour-testing/issues/2) | `test_month_zero_must_show_validation_error` |
| 3 | Поле владельца принимает значение `123456` | [#3](https://github.com/LediDi060/qa-tour-testing/issues/3) | `test_numeric_holder_must_show_validation_error` |
| 4 | Пустой CVC ошибочно подсвечивает корректного владельца | [#4](https://github.com/LediDi060/qa-tour-testing/issues/4) | `test_blank_cvc_must_not_mark_valid_holder_as_invalid` |

Все четыре дефекта воспроизведены браузерными тестами, скриншоты прикреплены к Issues. История запусков, JUnit XML и изображения доступны в разделе [Actions](https://github.com/LediDi060/qa-tour-testing/actions); изображения также находятся в [ветке evidence](https://github.com/LediDi060/qa-tour-testing/tree/evidence/screenshots).

## Документация

- [Чек-лист проверок](docs/manual-test-checklist.md) — набор сценариев для обеих форм.
- [Протокол выполненных проверок](docs/test-execution-report.md) — фактические результаты, входные данные, подтверждения и ограничения.
- [Технический отчёт](docs/verification.md) — окружение и анализ прогонов.
- [Шаблон баг-репорта](.github/ISSUE_TEMPLATE/bug_report.md).

## CI/CD

Workflow `.github/workflows/ci.yml` запускается при каждом `push` в `main`, при `pull_request` и вручную. Он собирает сервис, ожидает готовности HTTP, запускает браузерные проверки, сохраняет JUnit/XML и скриншоты, останавливает Docker и публикует изображения в отдельной ветке `evidence`. Красный статус формируется реальными проваленными проверками, а не ошибкой подготовки окружения.


## Расширенная проверка чек-листа

Ручная проверка всех пунктов чек-листа выполнена пользователем (подтверждено 9 декабря 2026 года). Дополнительно 17 типов проверок воспроизведены через Selenium для обоих способов покупки; результаты автоматизации представлены отдельно.

[Подтверждённый запуск Extended checklist](https://github.com/LediDi060/qa-tour-testing/actions/runs/48180899237): **34 PASS, 0 FAIL, 0 TIMEOUT**. Проверки валидных полей подтверждают начало отправки и отсутствие ошибок валидации; корректный результат банка отдельно проверяют smoke-тесты. Проверка повторного нажатия подтверждает блокировку кнопки во время запроса, но не подсчитывает запросы сети.

[Основная сборка UI regression](https://github.com/LediDi060/qa-tour-testing/actions/runs/48180899270): **2 PASS, 4 FAIL** на подтверждённых дефектах, как требует задание.

- [Отмеченный чек-лист](docs/manual-test-checklist.md)
- [Фактические результаты](docs/test-execution-report.md)

Основной CI запускает `pytest -m "not checklist"`, а отдельный workflow `.github/workflows/checklist.yml` запускает `pytest -m checklist -v`. Ранее возникавшие тайм-ауты были связаны с ожиданием банковского уведомления в тестах, проверявших только валидацию и блокировку кнопки; лишнее ожидание удалено, а успешная оплата по-прежнему проверяется отдельно.
