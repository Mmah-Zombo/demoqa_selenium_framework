import pytest
from pages.widgets_page import WidgetsPage


@pytest.mark.widgets
def test_accordion_first_section_has_content(driver):
    page = WidgetsPage(driver)
    page.open_accordion()
    panel_text = page.accordion_first_panel_text()
    assert len(panel_text) > 20
    assert "lorem ipsum" in panel_text.lower()


@pytest.mark.widgets
def test_autocomplete_can_select_green_suggestion(driver):
    page = WidgetsPage(driver)
    page.open_autocomplete()
    page.enter_autocomplete("Green")
    page.choose_autocomplete_suggestion("Green")
    assert "Green" in page.autocomplete_selected_value()


@pytest.mark.widgets
def test_date_picker_accepts_a_date(driver):
    page = WidgetsPage(driver)
    page.open_date_picker()
    selected = page.set_date("11/28/2026")
    assert selected == "11/28/2026"


@pytest.mark.widgets
def test_old_style_select_menu_changes_selected_option(driver):
    page = WidgetsPage(driver)
    page.open_select_menu()
    selected = page.choose_old_style_option("Purple")
    assert selected == "Purple"


@pytest.mark.widgets
def test_progress_bar_can_reach_one_hundred_percent(driver):
    page = WidgetsPage(driver)
    page.open_progress_bar()
    page.start_progress()
    assert page.wait_for_progress_complete()
