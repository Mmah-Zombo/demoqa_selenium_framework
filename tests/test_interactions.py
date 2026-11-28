import pytest
from pages.interactions_page import InteractionsPage


@pytest.mark.interactions
def test_sortable_list_items_can_be_reordered(driver):
    page = InteractionsPage(driver)
    page.open_sortable()
    before = [item.text for item in page.sortable_items()]
    after = page.move_first_sortable_item_to_second()
    assert before != after


@pytest.mark.interactions
def test_selectable_list_item_becomes_active(driver):
    page = InteractionsPage(driver)
    page.open_selectable()
    item_class = page.select_first_list_item()
    assert "active" in item_class


@pytest.mark.interactions
def test_resizable_box_changes_dimensions(driver):
    page = InteractionsPage(driver)
    page.open_resizable()
    before, after = page.resize_box()
    assert after != before


@pytest.mark.interactions
def test_draggable_box_changes_position(driver):
    page = InteractionsPage(driver)
    page.open_draggable()
    before, after = page.drag_simple_box()
    assert before != after


@pytest.mark.interactions
def test_droppable_target_confirms_drop(driver):
    page = InteractionsPage(driver)
    page.open_droppable()
    target_text, target_class = page.drop_drag_me_on_target()
    assert "dropped" in target_text.lower()
    assert "ui-state-highlight" in target_class
