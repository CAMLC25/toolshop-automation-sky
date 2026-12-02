"""UI - filters and the price slider (spec 3.2)."""
import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = [pytest.mark.ui, pytest.mark.regression]


def test_price_slider_max_20_shows_only_products_up_to_20(page):
    """Goal: the price slider limits the maximum price.
    Precondition: none (the slider starts at 1 - 100).
    Expected: after 4 x PageDown the slider reads 20 and every price on the grid is <= 20."""
    home = HomePage(page).open()
    expected_names = home.lower_max_price(presses=4)
    expect(home.price_slider_max).to_have_attribute("aria-valuenow", "20")
    expect(home.product_names).to_have_text(expected_names)
    prices = home.prices()
    assert prices and all(p <= 20 for p in prices), prices
