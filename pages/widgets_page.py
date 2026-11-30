from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class WidgetsPage(BasePage):
    BASE_URL = "https://demoqa.com"
    ACCORDION_HEADING = (
        By.CSS_SELECTOR,
        ".accordion-item:first-child .accordion-button",
    )
    ACCORDION_PANEL = (
        By.CSS_SELECTOR,
        ".accordion-item:first-child .accordion-collapse.show",
    )
    PROGRESS_VALUE = (By.CSS_SELECTOR, "#progressBar [role='progressbar']")

    def open_accordion(self):
        # The live site spells this route "accordian".
        self.open(f"{self.BASE_URL}/accordian")

    def accordion_first_panel_text(self):
        heading = self.find_clickable(self.ACCORDION_HEADING)
        if heading.get_attribute("aria-expanded") != "true":
            self.scroll_to(heading)
            heading.click()
        panel = self.find_visible(self.ACCORDION_PANEL)
        return self.wait.until(lambda browser: panel.text.strip())

    def open_autocomplete(self):
        self.open(f"{self.BASE_URL}/auto-complete")

    def enter_autocomplete(self, value):
        field = self.find_visible((By.ID, "autoCompleteSingleInput"))
        field.send_keys(value)
        return field

    def choose_autocomplete_suggestion(self, text):
        self.click((By.XPATH, f"//div[contains(@class,'auto-complete__option') and normalize-space()='{text}']"))

    def autocomplete_selected_value(self):
        return self.find_visible((By.ID, "autoCompleteSingleContainer")).text

    def open_date_picker(self):
        self.open(f"{self.BASE_URL}/date-picker")

    def set_date(self, value):
        """Set the date without a Windows-only select-all shortcut.

        React Datepicker keeps its own state, so the field is focused and
        the text is selected in the page, then the keys are typed. The
        returned value is read back only after the input shows that date.
        """
        field = self.find_visible((By.ID, "datePickerMonthYearInput"))
        self.scroll_to(field)
        field.click()
        self.driver.execute_script("arguments[0].focus(); arguments[0].select();", field)
        field.send_keys(value)
        field.send_keys(Keys.ENTER)

        def committed(browser):
            current = browser.find_element(By.ID, "datePickerMonthYearInput").get_attribute(
                "value"
            )
            return current if current == value else False

        return self.wait_until(committed)

    def open_select_menu(self):
        self.open(f"{self.BASE_URL}/select-menu")

    def choose_old_style_option(self, visible_text):
        dropdown = self.find_visible((By.ID, "oldSelectMenu"))
        Select(dropdown).select_by_visible_text(visible_text)
        return Select(dropdown).first_selected_option.text

    def open_progress_bar(self):
        self.open(f"{self.BASE_URL}/progress-bar")

    def start_progress(self):
        self.click((By.ID, "startStopButton"))

    def wait_for_progress_complete(self):
        # The bar takes about ten seconds. A classroom network can run longer
        # than the page object's normal 12 second wait.
        return self.wait_until(
            lambda browser: browser.find_element(*self.PROGRESS_VALUE).get_attribute(
                "aria-valuenow"
            )
            == "100",
            timeout=30,
        )
