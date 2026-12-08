# При оплате в кредит форма принимает владельца из одних цифр

**Статус:** дефект подтверждён браузерным воспроизведением Selenium; ручная проверка чек-листа завершена пользователем.

**Шаги:** открыть приложение, выбрать «Купить в кредит», заполнить номер `4444 4444 4444 4441`, месяц `12`, будущий год, владельца `123456`, CVC `123`, отправить форму.

**Факт по исходникам:** незакреплённое регулярное выражение для имени допускает совпадение с пустой строкой.

**Ожидаемо:** ошибка валидации у владельца, форма не отправляется.

**Окружение:** Ubuntu 26.04, Google Chrome 158.0.8127.88 (headless), Python 3.11.18, Selenium 4.54.0, MySQL 8 (Docker).

**Скриншот:** [реальный снимок браузерного воспроизведения](https://github.com/LediDi060/qa-tour-testing/blob/evidence/screenshots/test_numeric_holder_must_show_validation_error.png).

**Автотест:** `tests/test_payment_defects.py::test_numeric_holder_must_show_validation_error`.

**GitHub Issue:** [#3](https://github.com/LediDi060/qa-tour-testing/issues/3).

**Результат автоматизации:** [2 PASS, 4 FAIL на подтверждённых дефектах](https://github.com/LediDi060/qa-tour-testing/actions/runs/48180899270).
