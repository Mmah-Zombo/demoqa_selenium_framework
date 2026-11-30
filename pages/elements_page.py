from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from pages.base_page import BasePage


class ElementsPage(BasePage):
    BASE_URL = "https://demoqa.com"
    TEXT_BOX_URL = f"{BASE_URL}/text-box"
    CHECK_BOX_URL = f"{BASE_URL}/checkbox"
    RADIO_URL = f"{BASE_URL}/radio-button"
    BUTTONS_URL = f"{BASE_URL}/buttons"
    WEB_TABLES_URL = f"{BASE_URL}/webtables"

    FULL_NAME = (By.ID, "userName")
    EMAIL = (By.ID, "userEmail")
    CURRENT_ADDRESS = (By.ID, "currentAddress")
    PERMANENT_ADDRESS = (By.ID, "permanentAddress")
    TABLE_FIRST_NAME = (
        By.CSS_SELECTOR,
        "#firstName, input[placeholder='First Name']",
    )
    TABLE_LAST_NAME = (
        By.CSS_SELECTOR,
        "#lastName, input[placeholder='Last Name']",
    )
    TABLE_EMAIL = (
        By.CSS_SELECTOR,
        "#userEmail, input[placeholder='name@example.com']",
    )
    TABLE_AGE = (By.CSS_SELECTOR, "#age, input[placeholder='Age']")
    TABLE_SALARY = (By.CSS_SELECTOR, "#salary, input[placeholder='Salary']")
    TABLE_DEPARTMENT = (
        By.CSS_SELECTOR,
        "#department, input[placeholder='Department']",
    )
    SUBMIT = (By.ID, "submit")
    OUTPUT_NAME = (By.ID, "name")
    OUTPUT_EMAIL = (By.ID, "email")
    # currentAddress and permanentAddress also exist on the textareas.
    # Read the paragraphs inside #output so the assertion sees the result.
    OUTPUT_CURRENT_ADDRESS = (By.CSS_SELECTOR, "#output #currentAddress")
    OUTPUT_PERMANENT_ADDRESS = (By.CSS_SELECTOR, "#output #permanentAddress")
    NO_RADIO = (By.ID, "noRadio")

    def open_text_box(self):
        self.open(self.TEXT_BOX_URL)

    def submit_text_box(self, name, email, current_address, permanent_address=""):
        self.type_text(self.FULL_NAME, name)
        self.type_text(self.EMAIL, email)
        self.type_text(self.CURRENT_ADDRESS, current_address)
        self.type_text(self.PERMANENT_ADDRESS, permanent_address)
        self.click(self.SUBMIT)

    def output_name(self):
        return self.find_visible(self.OUTPUT_NAME).text

    def output_email(self):
        return self.find_visible(self.OUTPUT_EMAIL).text

    def output_current_address(self):
        return self.find_visible(self.OUTPUT_CURRENT_ADDRESS).text

    def output_permanent_address(self):
        return self.find_visible(self.OUTPUT_PERMANENT_ADDRESS).text

    def output_paragraphs(self, settle_seconds=2):
        """Return the text of any #output paragraphs.

        An empty Text Box submit does not create those paragraphs. The short
        settle time distinguishes that from a result that has not painted yet.
        """
        seen = []

        def collect(browser):
            nonlocal seen
            seen = [
                element.text.strip()
                for element in browser.find_elements(By.CSS_SELECTOR, "#output p")
                if element.is_displayed() and element.text.strip()
            ]
            return seen or False

        try:
            self.wait_until(collect, timeout=settle_seconds)
        except TimeoutException:
            return []
        return seen

    def submitted_email_if_present(self):
        matches = self.driver.find_elements(*self.OUTPUT_EMAIL)
        return matches[0].text if matches else ""

    def show_email_field(self):
        self.scroll_to(self.find_visible(self.EMAIL))

    def email_type(self):
        return self.find_visible(self.EMAIL).get_attribute("type")

    def email_value(self):
        return self.find_visible(self.EMAIL).get_attribute("value")

    def email_validation_state(self):
        field = self.find_visible(self.EMAIL)
        return self.driver.execute_script(
            """
            return {
                valid: arguments[0].validity.valid,
                typeMismatch: arguments[0].validity.typeMismatch
            };
            """,
            field,
        )

    def open_checkbox(self):
        self.open(self.CHECK_BOX_URL)

    def select_home_checkbox(self):
        locator = (By.CSS_SELECTOR, ".rc-tree-checkbox[aria-label='Select Home']")
        checkbox = self.find_clickable(locator)
        self.scroll_to(checkbox)
        checkbox.click()
        return self.wait.until(
            lambda browser: browser.find_element(*locator).get_attribute("aria-checked")
            == "true"
        )

    def checkbox_result(self):
        return self.find_visible((By.ID, "result")).text

    def open_radio(self):
        self.open(self.RADIO_URL)

    def select_radio(self, option):
        locator = (By.CSS_SELECTOR, f"label[for='{option}Radio']")
        label = self.find_clickable(locator)
        self.scroll_to(label)
        label.click()

    def radio_result(self):
        return self.find_visible((By.CLASS_NAME, "text-success")).text

    def radio_result_if_present(self):
        matches = [
            element
            for element in self.driver.find_elements(By.CLASS_NAME, "text-success")
            if element.is_displayed()
        ]
        return matches[0].text if matches else ""

    def no_radio_is_disabled(self):
        radio = self.find_visible(self.NO_RADIO)
        return (not radio.is_enabled()) or radio.get_attribute("disabled") is not None

    def click_no_radio_label(self):
        label = self.find_clickable((By.CSS_SELECTOR, "label[for='noRadio']"))
        self.scroll_to(label)
        label.click()

    def open_buttons(self):
        self.open(self.BUTTONS_URL)

    def double_click_button(self):
        button = self.find_clickable((By.ID, "doubleClickBtn"))
        self.scroll_to(button)
        ActionChains(self.driver).move_to_element(button).double_click().perform()

    def double_click_result(self):
        return self.find_visible((By.ID, "doubleClickMessage")).text

    def open_web_tables(self):
        self.open(self.WEB_TABLES_URL)

    def add_table_record(self, first, last, email, age, salary, department):
        self.click((By.ID, "addNewRecordButton"))
        self.wait_until(
            lambda browser: next(
                (
                    element
                    for element in browser.find_elements(*self.TABLE_FIRST_NAME)
                    if element.is_displayed()
                ),
                False,
            ),
            timeout=30,
        )
        self.type_text(self.TABLE_FIRST_NAME, first)
        self.type_text(self.TABLE_LAST_NAME, last)
        self.type_text(self.TABLE_EMAIL, email)
        self.type_text(self.TABLE_AGE, str(age))
        self.type_text(self.TABLE_SALARY, str(salary))
        self.type_text(self.TABLE_DEPARTMENT, department)
        self.click((By.ID, "submit"))
        return self.table_row_for_email(email)

    def table_row_for_email(self, email):
        """Return the cell texts of the row that contains this email."""

        def matching_row(browser):
            for row in browser.find_elements(By.CSS_SELECTOR, "table tr"):
                cells = [
                    cell.text.strip() for cell in row.find_elements(By.TAG_NAME, "td")
                ]
                if email in cells:
                    return cells
            for row in browser.find_elements(By.CSS_SELECTOR, ".rt-tr"):
                cells = [
                    cell.text.strip()
                    for cell in row.find_elements(By.CSS_SELECTOR, ".rt-td")
                ]
                if email in cells:
                    return cells
            return False

        return self.wait_until(matching_row, timeout=30)
