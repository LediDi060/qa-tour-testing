# При оплате отклонённой картой приложение показывает успешную операцию

**Статус:** дефект подтверждён браузерным воспроизведением Selenium; ручная проверка чек-листа завершена пользователем.

**Шаги:** открыть http://localhost:8080, нажать «Купить», заполнить номером `4444 4444 4444 4442`, месяцем `12`, будущим годом, владельцем `Ivan Ivanov`, CVC `123`, нажать «Продолжить».

**Факт по исходникам:** API возвращает HTTP 200 с `status=DECLINED`, UI проверяет только `response.ok`.

**Ожидаемо:** «Ошибка! Банк отказал в проведении операции.», не сообщение об успехе.

**Окружение:** Ubuntu 26.04, Google Chrome 158.0.8127.88 (headless), Python 3.11.18, Selenium 4.54.0, MySQL 8 (Docker).

**Скриншот:** [реальный снимок браузерного воспроизведения](https://github.com/LediDi060/qa-tour-testing/blob/evidence/screenshots/test_declined_payment_must_show_bank_refusal.png).

**Автотест:** `tests/test_payment_defects.py::test_declined_payment_must_show_bank_refusal`.

**GitHub Issue:** [#1](https://github.com/LediDi060/qa-tour-testing/issues/1).

**Результат автоматизации:** [2 PASS, 4 FAIL на подтверждённых дефектах](https://github.com/LediDi060/qa-tour-testing/actions/runs/48180899270).
