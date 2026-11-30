from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from pages.base_page import BasePage


class InteractionsPage(BasePage):
    BASE_URL = "https://demoqa.com"

    def open_sortable(self):
        self.open(f"{self.BASE_URL}/sortable")

    def sortable_items(self):
        locator = (By.CSS_SELECTOR, "#demo-tabpane-list .list-group-item")
        self.wait.until(
            lambda browser: (items := browser.find_elements(*locator))
            and all(
                item.get_attribute("draggable") == "true"
                and item.get_attribute("data-handler-id")
                for item in items
            )
        )
        return self.driver.find_elements(*locator)

    def move_first_sortable_item_to_second(self):
        items = self.sortable_items()
        before = [item.text for item in items]
        source, target = items[0], items[1]
        self.scroll_to(source)
        drop_offset_y = max(1, int(target.size["height"] * 0.35))
        ActionChains(self.driver).move_to_element(source).click_and_hold().pause(
            0.2
        ).move_to_element_with_offset(target, 0, drop_offset_y).pause(
            0.2
        ).release().perform()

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

        def selected(browser):
            current = browser.find_element(By.CSS_SELECTOR, "#verticalListContainer li")
            classes = current.get_attribute("class") or ""
            return classes if "active" in classes else False

        return self.wait_until(selected)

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
        # The live site spells this route "dragabble".
        self.open(f"{self.BASE_URL}/dragabble")
        # The box is in the HTML before jQuery UI has made it draggable.
        # A drag before this check does not move it.
        self.wait_until(
            lambda browser: browser.execute_script(
                """
                const box = document.querySelector('#dragBox');
                return !!window.jQuery?.ui
                    && !!window.jQuery.data(box, 'ui-draggable');
                """
            ),
            timeout=60,
        )

    def drag_simple_box(self):
        box = self.find_visible((By.ID, "dragBox"))
        self.scroll_to(box)
        before = box.location.copy()
        # Start on the padding. A press on the label selects the text instead.
        offset_x = -(box.size["width"] // 2) + 2
        offset_y = -(box.size["height"] // 2) + 2
        ActionChains(self.driver).move_to_element_with_offset(
            box, offset_x, offset_y
        ).click_and_hold().pause(0.1).move_by_offset(4, 0).pause(
            0.1
        ).move_by_offset(96, 60).pause(0.1).release().perform()

        def moved(browser):
            current = browser.find_element(By.ID, "dragBox").location.copy()
            return current if current != before else False

        after = self.wait.until(moved)
        return before, after

    def open_droppable(self):
        self.open(f"{self.BASE_URL}/droppable")
        # Both widgets must be initialised. The elements are visible earlier.
        self.wait_until(
            lambda browser: browser.execute_script(
                """
                const source = document.querySelector('#draggable');
                const target = document.querySelector('#droppable');
                return !!window.jQuery?.ui
                    && !!window.jQuery.data(source, 'ui-draggable')
                    && !!window.jQuery.data(target, 'ui-droppable');
                """
            ),
            timeout=60,
        )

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
