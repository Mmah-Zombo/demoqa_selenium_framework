from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage


class InteractionsPage(BasePage):
    BASE_URL = "https://demoqa.com"

    def open_sortable(self):
        self.open(f"{self.BASE_URL}/sortable")

    def sortable_items(self):
        locator = (By.CSS_SELECTOR, "#demo-tabpane-list .list-group-item")
        self.find_visible(locator)
        return self.driver.find_elements(*locator)

    def move_first_sortable_item_to_second(self):
        items = self.sortable_items()
        before = [item.text for item in items]
        source, target = items[0], items[1]
        self.scroll_to(source)
        ActionChains(self.driver).move_to_element(source).click_and_hold().pause(
            0.15
        ).move_by_offset(0, max(8, int(source.size["height"] * 0.45))).pause(
            0.1
        ).move_to_element(target).pause(0.1).move_by_offset(
            0, max(6, int(target.size["height"] * 0.2))
        ).pause(0.15).release().perform()

        def reordered(browser):
            current = [
                item.text
                for item in browser.find_elements(
                    By.CSS_SELECTOR, "#demo-tabpane-list .list-group-item"
                )
            ]
            return current if current != before else False

        return self.wait.until(reordered)

    def open_selectable(self):
        self.open(f"{self.BASE_URL}/selectable")

    def select_first_list_item(self):
        item = self.find_clickable((By.CSS_SELECTOR, "#verticalListContainer li"))
        self.scroll_to(item)
        item.click()
        return item.get_attribute("class")

    def open_resizable(self):
        self.open(f"{self.BASE_URL}/resizable")

    def resize_box(self):
        box = self.find_visible((By.ID, "resizable"))
        handle = box.find_element(By.CSS_SELECTOR, ".react-resizable-handle")
        self.scroll_to(handle)
        before = (box.size["width"], box.size["height"])
        ActionChains(self.driver).move_to_element(handle).click_and_hold().pause(
            0.1
        ).move_by_offset(35, 25).pause(0.1).release().perform()

        def resized(browser):
            current_box = browser.find_element(By.ID, "resizable")
            current = (current_box.size["width"], current_box.size["height"])
            return current if current != before else False

        after = self.wait.until(resized)
        return before, after

    def open_draggable(self):
        self.open(f"{self.BASE_URL}/dragabble")

    def drag_simple_box(self):
        box = self.find_visible((By.ID, "dragBox"))
        self.scroll_to(box)
        before = box.location.copy()
        offset_x = -(box.size["width"] // 2) + 6
        offset_y = -(box.size["height"] // 2) + 6
        ActionChains(self.driver).move_to_element_with_offset(
            box, offset_x, offset_y
        ).click_and_hold().pause(0.1).move_by_offset(100, 60).pause(0.1).release().perform()

        def moved(browser):
            current = browser.find_element(By.ID, "dragBox").location.copy()
            return current if current != before else False

        after = self.wait.until(moved)
        return before, after

    def open_droppable(self):
        self.open(f"{self.BASE_URL}/droppable")
        self.wait = WebDriverWait(self.driver, 20)

    def drop_drag_me_on_target(self):
        source = self.find_visible((By.ID, "draggable"))
        target = self.find_visible((By.ID, "droppable"))
        self.scroll_to(target)
        # Begin on the source's blank padding to avoid selecting its label text.
        offset_x = -(source.size["width"] // 2) + 6
        offset_y = -(source.size["height"] // 2) + 6
        ActionChains(self.driver).move_to_element_with_offset(
            source, offset_x, offset_y
        ).click_and_hold().pause(0.15).move_by_offset(2, 2).pause(0.15).move_to_element(
            target
        ).pause(0.25).release().perform()

        def completed_drop(browser):
            target = browser.find_element(By.ID, "droppable")
            text = target.text
            classes = target.get_attribute("class")
            if "dropped!" in text.lower() and "ui-state-highlight" in classes:
                return text, classes
            return False

        return self.wait.until(
            completed_drop,
            message="The target did not confirm the completed drop.",
        )
