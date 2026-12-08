"""Page Object for AQA Shop using stable CSS classes from arui-feather.

The application has no data-test-id attributes on card fields. Instead,
each span.input contains a label span.input__top, input.input__control
and (when needed) an error span.input__sub. Fields are selected by
their visible label rather than XPath ancestry or document position.
"""
from datetime import datetime

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


class TourPage:
    FIELD_LABELS = {
        "number": "Номер карты",
        "month": "Месяц",
        "year": "Год",
        "holder": "Владелец",
        "cvc": "CVC/CVV",
    }

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, 20)

    def open(self):
        self.driver.get(self.base_url)
        self.wait.until(
            lambda d: "Путешествие дня" in d.find_element(By.CSS_SELECTOR, "body").text,
            message="Не открылась страница покупки тура",
        )
        return self

    def _button(self, caption, selector="button"):
        def locate(driver):
            for button in driver.find_elements(By.CSS_SELECTOR, selector):
                if button.is_displayed() and button.is_enabled() and button.text.strip() == caption:
                    return button
            return False

        return self.wait.until(locate, message=f"Не найдена активная кнопка «{caption}»")

    def choose(self, method="pay"):
        if method not in ("pay", "credit"):
            raise ValueError(f"Неизвестный способ оплаты: {method}")
        caption = "Купить в кредит" if method == "credit" else "Купить"
        self._button(caption).click()
        self.wait.until(
            lambda d: bool(d.find_elements(By.CSS_SELECTOR, "form span.input input")),
            message="Форма карты не появилась",
        )
        return self

    def _field_root(self, field):
        if field not in self.FIELD_LABELS:
            raise ValueError(f"Неизвестное поле: {field}")
        target = self.FIELD_LABELS[field]

        def locate(driver):
            for root in driver.find_elements(By.CSS_SELECTOR, "form span.input"):
                labels = root.find_elements(By.CSS_SELECTOR, "span.input__top")
                if labels and labels[0].text.strip() == target:
                    return root
            return False

        return self.wait.until(locate, message=f"Не найдено поле «{target}»")

    def _input(self, field):
        return self._field_root(field).find_element(By.CSS_SELECTOR, "input.input__control")

    def fill(self, field, value):
        control = self._input(field)
        control.clear()
        if value:
            control.send_keys(value.replace(" ", "") if field == "number" else value)
        return self

    def fill_valid(self, number="4444 4444 4444 4441", month="12", year=None,
                   holder="Ivan Ivanov", cvc="123"):
        if year is None:
            year = f"{(datetime.now().year + 1) % 100:02d}"
        for field, value in {
            "number": number,
            "month": month,
            "year": year,
            "holder": holder,
            "cvc": cvc,
        }.items():
            self.fill(field, value)
        return self

    def submit(self):
        self._button("Продолжить", selector="form button").click()
        return self

    def field_error(self, field):
        errors = self._field_root(field).find_elements(By.CSS_SELECTOR, "span.input__sub")
        return " ".join(node.text.strip() for node in errors if node.is_displayed()).strip()

    def is_submitting(self):
        return bool(self.driver.find_elements(By.CSS_SELECTOR, "form fieldset[disabled]"))

    def validation_observation(self, field, timeout=5):
        """Wait for a validation error OR observe that invalid data was submitted."""
        def inspect(_driver):
            error = self.field_error(field)
            submitting = self.is_submitting()
            if error or submitting:
                return {"error": error, "submitting": submitting}
            return False

        try:
            return WebDriverWait(self.driver, timeout).until(inspect)
        except TimeoutException:
            return {"error": self.field_error(field), "submitting": self.is_submitting()}

    def wait_for_outcome(self, timeout=30):
        # The application's bank request is randomly delayed for 1-10 seconds.
        def detect(driver):
            for notice in driver.find_elements(By.CSS_SELECTOR, "div.notification_visible"):
                if not notice.is_displayed():
                    continue
                if "Ошибка! Банк отказал в проведении операции." in notice.text:
                    return "DECLINED"
                if "Операция одобрена Банком." in notice.text:
                    return "APPROVED"
            return False

        return WebDriverWait(self.driver, timeout).until(
            detect, message="За 30 секунд не появилось уведомление о результате операции",
        )
