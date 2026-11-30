import csv
from pathlib import Path
import pytest
from pages.elements_page import ElementsPage

DATA_FILE = Path(__file__).parents[1] / "test_data" / "text_box_data.csv"


def read_text_box_data():
    with DATA_FILE.open(newline="", encoding="utf-8") as csv_file:
        return list(csv.DictReader(csv_file))


def record_id(record):
    return f"{record['expected']}-{record['name']}"


@pytest.mark.elements
@pytest.mark.parametrize("record", read_text_box_data(), ids=record_id)
def test_text_box_csv_records(driver, record):
    """Each CSV row is one execution. The expected column selects the check."""
    page = ElementsPage(driver)
    page.open_text_box()
    page.submit_text_box(
        record["name"], record["email"], record["current_address"],
        record["permanent_address"]
    )
    if record["expected"] == "rejected":
        validation = page.email_validation_state()
        assert page.email_value() == record["email"]
        assert validation["typeMismatch"] is True
        assert validation["valid"] is False
        assert page.submitted_email_if_present() == ""
        return
    assert record["name"] in page.output_name()
    assert record["email"] in page.output_email()
    assert record["current_address"] in page.output_current_address()
    assert record["permanent_address"] in page.output_permanent_address()


@pytest.mark.elements
def test_text_box_rejects_invalid_email_format(driver):
    """Browser validation rejects a malformed email and prevents submission."""
    page = ElementsPage(driver)
    page.open_text_box()
    page.submit_text_box("Test User", "not-an-email", "Freetown")
    assert page.email_type() == "email"
    assert page.email_value() == "not-an-email"
    validation = page.email_validation_state()
    assert validation["typeMismatch"] is True
    assert validation["valid"] is False
    assert page.submitted_email_if_present() == ""
    page.show_email_field()


@pytest.mark.elements
def test_text_box_empty_submit_shows_no_output(driver):
    """An empty submit is allowed, and DemoQA renders no output paragraphs."""
    page = ElementsPage(driver)
    page.open_text_box()
    page.submit_text_box("", "", "", "")
    assert page.output_paragraphs() == []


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
def test_disabled_no_radio_cannot_be_selected(driver):
    """The No option is disabled, so choosing its label does not select it."""
    page = ElementsPage(driver)
    page.open_radio()
    assert page.no_radio_is_disabled() is True
    page.click_no_radio_label()
    assert page.no_radio_is_disabled() is True
    assert page.radio_result_if_present().lower() != "no"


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
    cells = page.add_table_record(
        first="Ada", last="Tester", email="ada.tester@example.com",
        age=25, salary=5000, department="QA"
    )
    assert "Ada" in cells
    assert "Tester" in cells
    assert "25" in cells
    assert "ada.tester@example.com" in cells
    assert "5000" in cells
    assert "QA" in cells
