from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Common browser actions shared by all page objects."""

    def __init__(self, driver, timeout=12):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        expected_url = url.rstrip("/")
        initial_app_wait = not getattr(
            self.driver, "_demoqa_app_boot_attempted", False
        )
        # The first DemoQA page loads a large bundle. Later pages still get
        # one retry, because a short network drop would otherwise fail the test.
        timeout = 90 if initial_app_wait else 20
        last_error = None
        for _attempt in range(2):
            self.driver.get(url)
            try:
                WebDriverWait(self.driver, timeout).until(
                    lambda browser: browser.current_url.rstrip("/") == expected_url
                    and browser.execute_script(
                        """
                        return document.readyState !== 'loading'
                            && document.body
                            && document.body.innerText.trim().length > 0;
                        """
                    )
                )
                self.driver._demoqa_app_boot_attempted = True
                return
            except TimeoutException as error:
                last_error = error
        raise last_error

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

    def wait_until(self, condition, timeout=None, message=None):
        """Wait without changing the page object's normal timeout."""
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        if message is None:
            return wait.until(condition)
        return wait.until(condition, message)
