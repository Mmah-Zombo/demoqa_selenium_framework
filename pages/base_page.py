from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Common browser actions shared by all page objects."""

    def __init__(self, driver, timeout=12):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        expected_url = url.rstrip("/")
        for attempt in range(2):
            self.driver.get(url)
            try:
                self.wait.until(
                    lambda browser: browser.current_url.rstrip("/")
                    == expected_url
                    and browser.execute_script(
                        """
                        return document.readyState !== 'loading'
                            && document.body
                            && document.body.innerText.trim().length > 0;
                        """
                    )
                )
                return
            except TimeoutException:
                if attempt == 1:
                    raise

    def find_visible(self, locator):
        return self.wait.until(
            lambda browser: next(
                (
                    element
                    for element in browser.find_elements(*locator)
                    if element.is_displayed()
                ),
                False,
            )
        )

    def find_clickable(self, locator):
        return self.wait.until(
            lambda browser: next(
                (
                    element
                    for element in browser.find_elements(*locator)
                    if element.is_displayed() and element.is_enabled()
                ),
                False,
            )
        )

    def click(self, locator):
        element = self.find_clickable(locator)
        self.scroll_to(element)
        self.find_clickable(locator).click()

    def type_text(self, locator, text, clear_first=True):
        element = self.find_visible(locator)
        if clear_first:
            element.clear()
        element.send_keys(text)
        return element

    def scroll_to(self, element):
        self.driver.execute_script(
            """
            arguments[0].scrollIntoView({
                block: 'start', inline: 'nearest', behavior: 'instant'
            });
            window.scrollBy({top: -96, behavior: 'instant'});
            """,
            element,
        )
