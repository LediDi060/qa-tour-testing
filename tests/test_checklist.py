"""Automated browser execution of manual checklist scenarios.

Each input is set once on a fresh form. The React masked inputs can restore
previous values if a test fills a valid value and then tries to clear it.
Tests therefore assert their own preconditions before submission.
"""
from datetime import datetime

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from tests.pages.tour_page import TourPage


METHODS = ("pay", "credit")


def form(browser, base_url, method):
    return TourPage(browser, base_url).open().choose(method)


@pytest.mark.checklist
@pytest.mark.parametrize("method", METHODS)
def test_form_opens(browser, base_url, method):
    page = form(browser, base_url, method)
    assert page._input("number").is_displayed(), f"{method}: card form did not open"


@pytest.mark.checklist
@pytest.mark.parametrize("method", METHODS)
def test_all_required_fields_present(browser, base_url, method):
    page = form(browser, base_url, method)
    absent = [field for field in page.FIELD_LABELS if not page._input(field).is_displayed()]
    assert not absent, f"{method}: fields are missing: {absent}"


INVALID = (
    ("empty_card", "number", ""),
    ("short_card_15_digits", "number", "4444 4444 4444 444"),
    ("empty_month", "month", ""),
    ("month_13", "month", "13"),
    ("expired_year", "year", "EXPIRED"),
    ("empty_holder", "holder", ""),
    ("empty_cvc", "cvc", ""),
    ("short_cvc_2_digits", "cvc", "12"),
)


@pytest.mark.checklist
@pytest.mark.parametrize("method", METHODS)
@pytest.mark.parametrize("case,field,value", INVALID, ids=[x[0] for x in INVALID])
def test_invalid_inputs_are_rejected(browser, base_url, method, case, field, value):
    page = form(browser, base_url, method)
    if value == "EXPIRED":
        value = f"{(datetime.now().year - 1) % 100:02d}"
    # Set the invalid value directly on a fresh form, without clear/retype.
    page.fill_valid(**{field: value})
    actual_value = page._input(field).get_attribute("value") or ""
    normalized = lambda s: "".join(c for c in s if c.isdigit()) if field in ("number","month","year","cvc") else s
    assert normalized(actual_value) == normalized(value), (
        f"TEST SETUP: {method}/{case} entered {value!r} but input holds "
        f"{actual_value!r}; do not classify as a product defect"
    )
    page.submit()
    result = page.validation_observation(field, timeout=5)
    assert result["error"], (
        f"{method}/{case}: invalid {field}={actual_value!r} did not show an error; "
        f"submission started={result['submitting']}"
    )


@pytest.mark.checklist
@pytest.mark.parametrize("method", METHODS)
def test_card_input_limits_length_to_16_digits(browser, base_url, method):
    page = form(browser, base_url, method)
    page.fill("number", "4444 4444 4444 44411")
    stored_value = page._input("number").get_attribute("value") or ""
    digits = "".join(c for c in stored_value if c.isdigit())
    assert len(digits) <= 16, (
        f"{method}: card input retained {len(digits)} digits: {stored_value!r}"
    )


VALID = (
    ("month_01_future", {"month": "01"}),
    ("month_12_future", {"month": "12"}),
    ("future_year", {"year": "FUTURE"}),
    ("alphabetic_holder", {"holder": "Ivan Ivanov"}),
    ("cvc_3_digits", {"cvc": "123"}),
)


@pytest.mark.checklist
@pytest.mark.parametrize("method", METHODS)
@pytest.mark.parametrize("case,overrides", VALID, ids=[x[0] for x in VALID])
def test_valid_inputs_are_accepted(browser, base_url, method, case, overrides):
    page = form(browser, base_url, method)
    data = dict(overrides)
    if data.get("year") == "FUTURE":
        data["year"] = f"{(datetime.now().year + 1) % 100:02d}"
    page.fill_valid(**data).submit()
    # Check that valid input starts an operation; success messaging has a
    # dedicated smoke test, so this check does not depend on toast visibility.
    WebDriverWait(browser, 5).until(
        lambda _driver: page.is_submitting(),
        message=f"{method}/{case}: valid values did not initiate submission",
    )
    errors = {}
    for field in page.FIELD_LABELS:
        error = page.field_error(field)
        if error:
            errors[field] = error
    assert not errors, f"{method}/{case}: valid fields have errors: {errors}"


@pytest.mark.checklist
@pytest.mark.parametrize("method", METHODS)
def test_duplicate_click_is_blocked_while_sending(browser, base_url, method):
    page = form(browser, base_url, method)
    page.fill_valid()
    button = page._button("Продолжить", "form button")
    button.click()
    WebDriverWait(browser, 5).until(
        lambda d: bool(d.find_elements(By.CSS_SELECTOR, "form fieldset[disabled]")),
        message=f"{method}: form was not disabled during request",
    )
    assert not button.is_enabled(), (
        f"{method}: submit button remains enabled during the in-flight request"
    )
    # This check targets duplicate-click prevention, not the approval toast.
