import base64
from datetime import datetime
import os
from pathlib import Path
import pytest
from pytest_html import extras
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

REPORTS_DIR = Path(__file__).parent / "reports"
SCREENSHOTS_DIR = REPORTS_DIR / "screenshots"
SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)


@pytest.fixture(scope="session")
def driver():
    """Run one Chrome session per pytest invocation and always close it."""
    options = Options()
    # Avoid waiting for DemoQA's third-party page resources; page objects wait
    # for each control they use after navigation.
    options.page_load_strategy = "none"
    # Keep Chrome visible so the group can demonstrate what the tests do.
    if os.environ.get("SELENIUM_HEADLESS", "").lower() in {"1", "true", "yes"}:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")

    browser = webdriver.Chrome(options=options)
    browser.set_page_load_timeout(30)
    try:
        yield browser
    finally:
        browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Capture a screenshot when a test fails during its call phase."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        browser = item.funcargs.get("driver")
        if browser:
            safe_name = "".join(
                character if character.isalnum() or character in "-_" else "_"
                for character in item.nodeid
            )
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            screenshot_path = SCREENSHOTS_DIR / f"{safe_name}_{timestamp}.png"
            try:
                if browser.save_screenshot(str(screenshot_path)):
                    screenshot_base64 = base64.b64encode(
                        screenshot_path.read_bytes()
                    ).decode("ascii")
                    report.extras = list(getattr(report, "extras", []))
                    report.extras.append(
                        extras.image(
                            screenshot_base64,
                            name="Failure screenshot",
                            mime_type="image/png",
                        )
                    )
                report.screenshot_path = str(screenshot_path)
            except Exception:
                report.screenshot_path = None
