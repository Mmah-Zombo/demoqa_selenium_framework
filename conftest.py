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
PASSED_DIR = SCREENSHOTS_DIR / "passed"
FAILED_DIR = SCREENSHOTS_DIR / "failures"
CHROME_CACHE_DIR = Path(__file__).parent / ".pytest_cache" / "chrome-cache"
PASSED_DIR.mkdir(parents=True, exist_ok=True)
FAILED_DIR.mkdir(parents=True, exist_ok=True)
CHROME_CACHE_DIR.mkdir(parents=True, exist_ok=True)


@pytest.fixture(scope="session")
def driver():
    """Run one Chrome session per pytest invocation and always close it."""
    options = Options()
    # Reuse static DemoQA app assets across the requested separate pytest runs.
    options.add_argument(f"--disk-cache-dir={CHROME_CACHE_DIR}")
    # DemoQA pulls in third-party ads. Waiting for every asset makes navigation
    # time out. Page objects wait for the control they are about to use.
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


def _safe_node_name(nodeid):
    return "".join(
        character if character.isalnum() or character in "-_" else "_"
        for character in nodeid
    )


def _save_screenshot(browser, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not browser.save_screenshot(str(path)):
        raise RuntimeError(f"Chrome did not write {path}")
    return path


def _note_screenshot_problem(report, error):
    message = f"Screenshot was not saved: {type(error).__name__}: {error}"
    report.screenshot_error = message
    report.extras = list(getattr(report, "extras", []))
    report.extras.append(extras.text(message))


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Save a passing screenshot, and keep a timestamped image on failure."""
    outcome = yield
    report = outcome.get_result()

    if report.when != "call":
        return
    browser = item.funcargs.get("driver")
    if not browser:
        return

    safe_name = _safe_node_name(item.nodeid)
    try:
        if report.passed:
            _save_screenshot(browser, PASSED_DIR / f"{safe_name}.png")
        elif report.failed:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            screenshot_path = FAILED_DIR / f"{safe_name}_{timestamp}.png"
            _save_screenshot(browser, screenshot_path)
            screenshot_base64 = base64.b64encode(screenshot_path.read_bytes()).decode(
                "ascii"
            )
            report.extras = list(getattr(report, "extras", []))
            report.extras.append(
                extras.image(
                    screenshot_base64,
                    name="Failure screenshot",
                    mime_type="image/png",
                )
            )
            report.screenshot_path = str(screenshot_path)
    except Exception as error:
        _note_screenshot_problem(report, error)
