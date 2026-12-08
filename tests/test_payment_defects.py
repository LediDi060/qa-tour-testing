"""Four regression checks based on code and API analysis; UI evidence pending."""
import pytest
from tests.pages.tour_page import TourPage


@pytest.mark.defect
def test_declined_payment_must_show_bank_refusal(browser, base_url):
    page = TourPage(browser, base_url).open().choose("pay")
    page.fill_valid(number="4444 4444 4444 4442").submit()
    assert page.wait_for_outcome() == "DECLINED", "Банковский отказ отображён как успех"


@pytest.mark.defect
def test_month_zero_must_show_validation_error(browser, base_url):
    page = TourPage(browser, base_url).open().choose("pay")
    page.fill_valid(month="00").submit()
    assert page.wait_for_field_error("month"), "Месяц 00 должен быть отклонён"


@pytest.mark.defect
def test_numeric_holder_must_show_validation_error(browser, base_url):
    page = TourPage(browser, base_url).open().choose("credit")
    page.fill_valid(holder="123456").submit()
    assert page.wait_for_field_error("holder"), "Имя владельца из цифр должно быть отклонено"


@pytest.mark.defect
def test_blank_cvc_must_not_mark_valid_holder_as_invalid(browser, base_url):
    page = TourPage(browser, base_url).open().choose("pay")
    page.fill_valid(cvc="").submit()
    assert not page.field_error("holder"), "Пустой CVC не должен подсвечивать заполненного владельца"
