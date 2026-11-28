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

    def submitted_email_if_present(self):
        matches = self.driver.find_elements(*self.OUTPUT_EMAIL)
        return matches[0].text if matches else ""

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
        self.type_text(self.TABLE_FIRST_NAME, first)
        self.type_text(self.TABLE_LAST_NAME, last)
        self.type_text(self.TABLE_EMAIL, email)
        self.type_text(self.TABLE_AGE, str(age))
        self.type_text(self.TABLE_SALARY, str(salary))
        self.type_text(self.TABLE_DEPARTMENT, department)
        self.click((By.ID, "submit"))
        return self.table_row_for_email(email)

    def table_row_for_email(self, email):
        def matching_row(browser):
            for row in browser.find_elements(By.CSS_SELECTOR, "table tr"):
                cells = row.find_elements(By.TAG_NAME, "td")
                if any(cell.text.strip() == email for cell in cells):
                    return row.text.strip()
            return False

        return self.wait.until(matching_row)
