"""Shared Fixtures for UI Testing with Playwright"""
import os
import time
import pytest

from collab.core.utils.config_reader import ConfigReader
from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.utils.playwright_manager import PlaywrightManager

logger = LoggerFactory.get_logger("TEST")


@pytest.fixture(scope='session')
def playwright_manager():
    """Session-level PlaywrightManager singleton."""
    manager = PlaywrightManager.get_instance()
    manager.start()
    yield manager
    manager.dispose()
    PlaywrightManager.reset_instance()


@pytest.fixture(scope='session')
def prop():
    """Load configuration properties."""
    ConfigReader.load_all_configs()
    return ConfigReader


@pytest.fixture()
def page(playwright_manager, prop):
    """Function-scoped Playwright page."""
    browser_name = prop.common.get("browser", "test.playwright.browser") or "chromium"
    headless = prop.common.get("browser", "test.playwright.headless") == "true"

    result = playwright_manager.get_browser_page(
        browser_type=browser_name,
        headless=headless
    )
    page_obj = result["page"]

    default_timeout = prop.common.get("waits", "test.wait.default")
    if default_timeout:
        page_obj.set_default_timeout(float(default_timeout) * 1000)

    yield page_obj

    # Cleanup: close page and context, keep browser alive for session
    try:
        page_obj.close()
        if result.get("context"):
            result["context"].close()
    except Exception:
        pass
    playwright_manager.default_page = None
    playwright_manager.default_context = None


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "test_status_" + rep.when, rep)


@pytest.fixture(scope="function", autouse=True)
def take_screenshot_as_per_status(request, prop):
    yield
    page_ref = None
    try:
        if 'page' in request.fixturenames:
            page_ref = request.getfixturevalue('page')
    except Exception:
        pass
    if not page_ref:
        return
    if request.node.test_status_setup.passed:
        screenshot_config = prop.common.get("screenshots", "test.screenshot.capture")
        time_string = ""
        if prop.common.get("screenshots", "test.screenshot.appendtimestring") == "true":
            time_string = time.strftime("%Y%m%d-%H%M%S")
        if request.node.test_status_call.failed and screenshot_config in ("failed", "all"):
            _save_screenshot(page_ref, request, prop, "failed", time_string)
        elif request.node.test_status_call.passed and screenshot_config in ("passed", "all"):
            _save_screenshot(page_ref, request, prop, "passed", time_string)


def _save_screenshot(page_ref, request, prop, status, time_string):
    directory = prop.common.get("screenshots", "test.screenshot.directory") + status + "/"
    try:
        name = f"screenshot_pw_{request.node.name}_{status}_{time_string}.png"
        if not os.path.exists(directory):
            os.makedirs(directory)
        page_ref.screenshot(path=directory + name, full_page=True)
        logger.info(f"Screenshot saved: {directory + name}")
    except Exception as e:
        logger.warning(f"Could not take screenshot: {e}")

