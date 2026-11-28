import csv
from pathlib import Path
import pytest
from pages.elements_page import ElementsPage

DATA_FILE = Path(__file__).parents[1] / "test_data" / "text_box_data.csv"


def read_text_box_data():
    with DATA_FILE.open(newline="", encoding="utf-8") as csv_file:
        return list(csv.DictReader(csv_file))


@pytest.mark.elements
@pytest.mark.parametrize("record", read_text_box_data())
def test_text_box_accepts_csv_data(driver, record):
    """Data-driven positive test: each CSV row is a separate test execution."""
    page = ElementsPage(driver)
    page.open_text_box()
    page.submit_text_box(
        record["name"], record["email"], record["current_address"],
        record["permanent_address"]
    )
    assert record["name"] in page.output_name()
    assert record["email"] in page.output_email()


@pytest.mark.elements
def test_text_box_rejects_invalid_email_format(driver):
    """Browser validation rejects a malformed email and prevents submission."""
    page = ElementsPage(driver)
    page.open_text_box()
    page.submit_text_box("Test User", "not-an-email", "Freetown")
    email_field = driver.find_element(*page.EMAIL)
    assert email_field.get_attribute("type") == "email"
    assert email_field.get_attribute("value") == "not-an-email"
    validation = page.email_validation_state()
    assert validation["typeMismatch"] is True
    assert validation["valid"] is False
    assert page.submitted_email_if_present() == ""


@pytest.mark.elements
def test_home_checkbox_can_be_selected(driver):
    page = ElementsPage(driver)
    page.open_checkbox()
    assert page.select_home_checkbox() is True
    assert "home" in page.checkbox_result().lower()


@pytest.mark.elements
def test_yes_radio_button_can_be_selected(driver):
    page = ElementsPage(driver)
    page.open_radio()
    page.select_radio("yes")
    assert page.radio_result().lower() == "yes"


@pytest.mark.elements
def test_double_click_button_displays_confirmation(driver):
    page = ElementsPage(driver)
    page.open_buttons()
    page.double_click_button()
    assert "double click" in page.double_click_result().lower()


@pytest.mark.elements
def test_new_web_table_record_is_displayed(driver):
    page = ElementsPage(driver)
    page.open_web_tables()
    row_text = page.add_table_record(
        first="Ada", last="Tester", email="ada.tester@example.com",
        age=25, salary=5000, department="QA"
    )
    assert "Ada" in row_text
    assert "Tester" in row_text
    assert "ada.tester@example.com" in row_text
    assert "QA" in row_text
