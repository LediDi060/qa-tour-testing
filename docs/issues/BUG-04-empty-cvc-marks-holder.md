# При пустом CVC ошибка появляется у заполненного поля «Владелец»

**Статус:** дефект подтверждён браузерным воспроизведением Selenium; ручная проверка чек-листа завершена пользователем.

**Шаги:** открыть приложение, выбрать «Купить», заполнить номер `4444 4444 4444 4441`, месяц `12`, будущий год, владельца `Ivan Ivanov`, оставить CVC пустым, отправить форму.

**Факт по исходникам:** обработка пустого CVC вызывает установку ошибки владельца.

**Ожидаемо:** ошибка у CVC, но заполненный владелец остаётся валидным.

**Окружение:** Ubuntu 26.04, Google Chrome 158.0.8127.88 (headless), Python 3.11.18, Selenium 4.54.0, MySQL 8 (Docker).

**Скриншот:** [реальный снимок браузерного воспроизведения](https://github.com/LediDi060/qa-tour-testing/blob/evidence/screenshots/test_blank_cvc_must_not_mark_valid_holder_as_invalid.png).

**Автотест:** `tests/test_payment_defects.py::test_blank_cvc_must_not_mark_valid_holder_as_invalid`.

**GitHub Issue:** [#4](https://github.com/LediDi060/qa-tour-testing/issues/4).

**Результат автоматизации:** [2 PASS, 4 FAIL на подтверждённых дефектах](https://github.com/LediDi060/qa-tour-testing/actions/runs/48180899270).
