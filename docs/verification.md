# Технический отчёт о тестировании

## Исходный сервис

Используется AQA Shop из `final_hw_service.zip` и конфигурация из `INSTALL.zip`. JAR загружается при Docker-сборке с контролем SHA-256: `fac9bb76040482de7edb50aed98b57e823d88a1e316a974b0f4e49e6613e17eb`.

В составе: MySQL 8, gate-simulator на Node.js 18 и основное Java-приложение на порту 8080.

## Тестовое окружение

- GitHub-hosted runner: Ubuntu 26.04.
- Google Chrome: 158.0.8127.88, headless.
- Python: 3.11.18.
- Pytest: 8.4.2.
- Selenium: 4.54.0.
- Подтверждение версий: [журналы GitHub Actions](https://github.com/LediDi060/qa-tour-testing/actions/runs/48173683975).

## Итоговый проверенный прогон

[GitHub Actions, 8 декабря 2026 года](https://github.com/LediDi060/qa-tour-testing/actions/runs/48173683975)

| Показатель | Результат |
| --- | --- |
| Выполнено Selenium-тестов | 6 |
| PASS (успешная покупка картой и в кредит) | 2 |
| FAIL (обнаруженные дефекты) | 4 |
| Ошибок тестового окружения в JUnit | 0 |
| Статус CI | Failed, ожидаемо |
| Docker-сборка и готовность приложения | Success |
| Сохранение артефактов и остановка Docker | Success |

Четыре результата FAIL:
1. `test_declined_payment_must_show_bank_refusal`: вместо DECLINED в интерфейсе показан APPROVED.
2. `test_month_zero_must_show_validation_error`: месяц `00` прошёл валидацию и началась отправка.
3. `test_numeric_holder_must_show_validation_error`: имя `123456` прошло валидацию и началась отправка.
4. `test_blank_cvc_must_not_mark_valid_holder_as_invalid`: ошибка пустого CVC появилась также у заполненного владельца.

Все четыре теста падают с диагностическими `AssertionError`, а не с `TimeoutException`.

## История проверок и стабильность

- [Первый прогон](https://github.com/LediDi060/qa-tour-testing/actions/runs/48166500425): 2 PASS, 4 FAIL.
- [Промежуточный прогон](https://github.com/LediDi060/qa-tour-testing/actions/runs/48167814913): один smoke-тест завершился тайм-аутом; требовалась стабилизация ожидания.
- [Исправленный прогон](https://github.com/LediDi060/qa-tour-testing/actions/runs/48173683975): 2 PASS, 4 FAIL. Селекторы полей используют стабильные CSS-классы, результаты уведомлений проверяются по видимому блоку, ошибки валидации превращены в явные проверки.

## Доказательства

- [Issues #1–#4](https://github.com/LediDi060/qa-tour-testing/issues) содержат ожидаемое/фактическое поведение, шаги, окружение, скриншоты и автотест.
- [Ветка evidence](https://github.com/LediDi060/qa-tour-testing/tree/evidence/screenshots) содержит скриншоты браузерных запусков.
- JUnit/XML, изображения и логи доступны на странице последнего проверенного прогона.

## Расширенный чек-лист и ограничения

[Extended checklist](https://github.com/LediDi060/qa-tour-testing/actions/runs/48180899237): 34 PASS, 0 FAIL, 0 TIMEOUT. Ранее два нестабильных теста ожидали кратковременное банковское уведомление, хотя их целью были валидация входных данных и состояние кнопки. После разделения проверок по назначению все 34 дополнительных сценария прошли. Успех самого платежа по-прежнему проверяют отдельные smoke-тесты.

[Основной UI regression](https://github.com/LediDi060/qa-tour-testing/actions/runs/48180899270): 2 PASS, 4 FAIL из-за реальных дефектов. Запуск инфраструктуры, скриншоты и JUnit сохранены.

Ручная проверка пунктов чек-листа завершена пользователем (подтверждено 9 декабря 2026 года). Дополнительные браузерные проверки сохранены как независимое подтверждение. Автотест блокировки проверяет состояние кнопки во время запроса; он не предназначен для подсчёта сетевых POST-запросов.
