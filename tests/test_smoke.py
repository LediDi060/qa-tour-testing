import pytest
from tests.pages.tour_page import TourPage


@pytest.mark.smoke
@pytest.mark.parametrize("method", ["pay", "credit"])
def test_approved_payment_success(browser, base_url, method):
    page = TourPage(browser, base_url).open().choose(method)
    page.fill_valid(number="4444 4444 4444 4441").submit()
    assert page.wait_for_outcome() == "APPROVED"
