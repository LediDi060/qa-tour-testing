# При вводе месяца 00 форма оплаты не показывает ошибку валидации

**Статус:** дефект подтверждён браузерным воспроизведением Selenium; ручная проверка чек-листа завершена пользователем.

**Шаги:** открыть приложение, нажать «Купить», ввести номер `4444 4444 4444 4441`, месяц `00`, будущий год, владельца `Ivan Ivanov` и CVC `123`, нажать «Продолжить».

**Факт по исходникам:** месяц проверяется только на превышение 12 и истечение срока в текущем году; для будущего года значение 00 проходит.

**Ожидаемо:** ошибка под месяцем, отправка невозможна.

**Окружение:** Ubuntu 26.04, Google Chrome 158.0.8127.88 (headless), Python 3.11.18, Selenium 4.54.0, MySQL 8 (Docker).

**Скриншот:** [реальный снимок браузерного воспроизведения](https://github.com/LediDi060/qa-tour-testing/blob/evidence/screenshots/test_month_zero_must_show_validation_error.png).

**Автотест:** `tests/test_payment_defects.py::test_month_zero_must_show_validation_error`.

**GitHub Issue:** [#2](https://github.com/LediDi060/qa-tour-testing/issues/2).

**Результат автоматизации:** [2 PASS, 4 FAIL на подтверждённых дефектах](https://github.com/LediDi060/qa-tour-testing/actions/runs/48180899270).
