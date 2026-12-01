import time
from playwright.sync_api import expect


def test_contact_form_validation_and_attachment(page):
    page.goto("https://practicesoftwaretesting.com/contact")
    page.get_by_test_id("first-name").fill("Cuong")
    page.get_by_test_id("last-name").fill("Nguyen")
    page.get_by_test_id("email").fill("cuong@example.com")
    page.get_by_test_id("message").fill("Hello Toolshop, this is a test message with enough length.")
    page.get_by_test_id("attachment").set_input_files("README.md")
    page.get_by_test_id("contact-submit").click()
    time.sleep(1)
    expect(page.locator("[data-test$='-error']").first).to_be_visible()
