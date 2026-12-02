"""Sprint 1 - 4 smoke tests for Toolshop.

Run: pytest -m smoke
"""
import re

import pytest
from playwright.sync_api import expect

from pages.contact_page import ContactPage
from pages.home_page import HomePage
from pages.login_page import LoginPage

pytestmark = pytest.mark.ui


# ---------------------------------------------------------------- Test 1
@pytest.mark.smoke
def test_search_keyword_shows_matching_products(page):
    """Goal: search filters the grid and main header/search labels are spelled right.
    Precondition: none.
    Expected: Contact/Search labels match, caption shows keyword, every product name contains it."""
    home = HomePage(page).open()
    expect(home.nav_contact).to_have_text("Contact")
    expect(home.search_button).to_have_text("Search")
    home.search("pliers")
    expect(home.search_completed).to_be_visible()
    expect(home.search_caption).to_contain_text("pliers")
    names = home.product_names.all_inner_texts()
    assert names, "search returned no products"
    assert all("pliers" in n.lower() for n in names), names


# ---------------------------------------------------------------- Test 2
@pytest.mark.smoke
def test_product_add_quantity_three_updates_cart_badge(page):
    """Goal: add-to-cart uses the chosen quantity.
    Precondition: product 'Claw Hammer' exists.
    Expected: toast 'Product added to shopping cart.' and the cart badge shows 3."""
    product = (
        HomePage(page)
        .open()
        .open_product("Claw Hammer")
        .add_to_cart(quantity=3)
    )
    expect(product.toast.first).to_have_text("Product added to shopping cart.")
    expect(product.cart_quantity).to_have_text("3")


# ---------------------------------------------------------------- Test 3
@pytest.mark.smoke
def test_login_wrong_password_shows_error(page):
    """Goal: invalid credentials are rejected.
    Precondition: an e-mail with no account.
    Expected: 'Invalid email or password' and the URL still ends with /auth/login."""
    login = LoginPage(page).open().login("nobody-here@example.com", "Wrong-Password-123")
    expect(login.error).to_contain_text("Invalid email or password")
    expect(page).to_have_url(re.compile(r"/auth/login$"))


# ---------------------------------------------------------------- Test 4
@pytest.mark.smoke
def test_contact_empty_form_shows_required_errors(page):
    """Goal: contact form validation for empty submission.
    Precondition: none.
    Expected: 'Subject is required' and 'Message is required' errors are visible."""
    contact = ContactPage(page).open().submit()
    expect(contact.errors.filter(has_text="Subject is required")).to_be_visible()
    expect(contact.errors.filter(has_text="Message is required")).to_be_visible()
