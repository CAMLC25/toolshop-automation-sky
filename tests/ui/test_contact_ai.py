"""UI test for contact form validation and attachment check (reviewed from AI draft)."""
import pytest
from playwright.sync_api import expect

from pages.contact_page import ContactPage


@pytest.mark.ui
@pytest.mark.regression
def test_contact_missing_subject_and_non_empty_file_shows_errors(page, tmp_path):
    """Goal: verify contact form rejects missing subject and non-empty attachment.
    Precondition: temporary non-empty .txt file created via tmp_path.
    Expected: errors 'Subject is required' and 'File should be empty.' are visible."""
    note = tmp_path / "note.txt"
    note.write_text("This file is not empty.", encoding="utf-8")

    contact = (
        ContactPage(page)
        .open()
        .fill_form(
            first="Cuong",
            last="Nguyen",
            email="cuong@example.com",
            subject="",
            message="Hello Toolshop, this is a test message with enough length.",
        )
        .attach(note)
        .submit()
    )

    expect(contact.errors.filter(has_text="Subject is required")).to_be_visible()
    expect(contact.errors.filter(has_text="File should be empty.")).to_be_visible()
