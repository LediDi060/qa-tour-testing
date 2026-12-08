"""Regression checks for four confirmed browser defects."""
import pytest
from tests.pages.tour_page import TourPage


@pytest.mark.defect
def test_declined_payment_must_show_bank_refusal(browser, base_url):
    page = TourPage(browser, base_url).open().choose("pay")
    page.fill_valid(number="4444 4444 4444 4442").submit()
    outcome = page.wait_for_outcome()
    assert outcome == "DECLINED", (
        f"Дефект #1: банк отклонил карту 4442, но интерфейс показал {outcome}"
    )


@pytest.mark.defect
def test_month_zero_must_show_validation_error(browser, base_url):
    page = TourPage(browser, base_url).open().choose("pay")
    page.fill_valid(month="00").submit()
    result = page.validation_observation("month")
    assert result["error"], (
        "Дефект #2: месяц '00' принят без сообщения об ошибке. "
        f"Отправка началась: {result['submitting']}"
    )


@pytest.mark.defect
def test_numeric_holder_must_show_validation_error(browser, base_url):
    page = TourPage(browser, base_url).open().choose("credit")
    page.fill_valid(holder="123456").submit()
    result = page.validation_observation("holder")
    assert result["error"], (
        "Дефект #3: числовое имя владельца '123456' принято без ошибки. "
        f"Отправка началась: {result['submitting']}"
    )


@pytest.mark.defect
def test_blank_cvc_must_not_mark_valid_holder_as_invalid(browser, base_url):
    page = TourPage(browser, base_url).open().choose("pay")
    page.fill_valid(cvc="").submit()
    cvc_result = page.validation_observation("cvc")
    assert cvc_result["error"], "Пустой CVC должен вызывать ошибку своего поля"
    holder_error = page.field_error("holder")
    assert not holder_error, (
        "Дефект #4: пустой CVC вызвал ошибку в корректно заполненном "
        f"поле «Владелец»: {holder_error}"
    )
