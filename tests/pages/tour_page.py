"""Page Object for the AQA Shop card form using stable label-based selectors."""
from datetime import datetime
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TourPage:
    FIELDS = {
        "number": "Номер карты",
        "month": "Месяц",
        "year": "Год",
        "holder": "Владелец",
        "cvc": "CVC/CVV",
    }

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, 15)

    def open(self):
        self.driver.get(self.base_url)
        self.wait.until(EC.presence_of_element_located(
            (By.XPATH, "//*[contains(text(),'Путешествие дня')]")))
        return self

    def choose(self, method="pay"):
        text = "Купить в кредит" if method == "credit" else "Купить"
        self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, f"//button[normalize-space(.)='{text}']"))).click()
        self.wait.until(lambda d: bool(self._input("number")))
        return self

    def _label(self, field):
        label = self.FIELDS[field]
        return self.wait.until(EC.presence_of_element_located(
            (By.XPATH, f"//span[contains(@class,'input__top') and normalize-space(.)='{label}']")))

    def _root(self, field):
        return self._label(field).find_element(By.XPATH, "../..")

    def _input(self, field):
        return self._root(field).find_element(By.CSS_SELECTOR, "input")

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
            "number": number, "month": month, "year": year,
            "holder": holder, "cvc": cvc,
        }.items():
            self.fill(field, value)
        return self

    def submit(self):
        self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(normalize-space(.), 'Продолжить')]"))).click()
        return self

    def field_error(self, field):
        errors = self._root(field).find_elements(By.CSS_SELECTOR, "span[class*='input__sub']")
        return " ".join(x.text.strip() for x in errors if x.is_displayed()).strip()

    def wait_for_field_error(self, field, timeout=4):
        return WebDriverWait(self.driver, timeout).until(lambda d: self.field_error(field))

    def wait_for_outcome(self, timeout=25):
        selectors = {
            "APPROVED": "Операция одобрена Банком.",
            "DECLINED": "Ошибка! Банк отказал в проведении операции.",
        }

        def current_status(_driver):
            found = []
            for status, phrase in selectors.items():
                els = self.driver.find_elements(
                    By.XPATH, f"//*[normalize-space(.)='{phrase}']")
                if any(e.is_displayed() for e in els):
                    found.append(status)
            return found[0] if found else False

        return WebDriverWait(self.driver, timeout).until(current_status)
