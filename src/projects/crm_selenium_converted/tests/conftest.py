"""
Shared Fixtures for UI Testing with Playwright
Converted project: CRM SignIn (from Java/Selenium/TestNG)
"""
import os
import sys
import time
import pytest

# Add framework src to path
framework_src = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
if framework_src not in sys.path:
    sys.path.insert(0, framework_src)

from collab.core.utils.config_reader import ConfigReader
from collab.core.utils.logger_factory import LoggerFactory

logger = LoggerFactory.get_logger("TEST")


@pytest.fixture()
def page(prop):
    """Playwright Page fixture for UI automation."""
    from collab.ui.utils.playwright_browser import PlaywrightBrowser

    logger.info('Initializing Playwright browser.')

    browser_context = PlaywrightBrowser.get_page({
        "browser": prop.common.get("browser", 'test.playwright.browser'),
        "environment": prop.common.get("browser", 'test.environment'),
        "headless": prop.common.get("browser", "test.playwright.headless")
    })

    page_obj = browser_context['page']

    default_timeout = prop.common.get("waits", 'test.wait.default')
    if default_timeout:
        page_obj.set_default_timeout(float(default_timeout) * 1000)

    logger.info("Playwright page initialized")

    yield page_obj

    logger.info('Closing Playwright browser.')
    PlaywrightBrowser.close_browser(browser_context)
    logger.info("Playwright browser closed.")


@pytest.fixture(scope='session')
def prop():
    """Load framework configuration properties."""
    logger.info("Loading properties")
    ConfigReader.load_all_configs()
    return ConfigReader


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Track test status for screenshot capture."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "test_status_" + rep.when, rep)


@pytest.fixture(scope="function", autouse=True)
def take_screenshot_on_failure(request, prop):
    """Automatically take screenshots on test failure."""
    yield

    page_ref = None
    try:
        if 'page' in request.fixturenames:
            page_ref = request.getfixturevalue('page')
    except Exception:
        pass

    if hasattr(request.node, 'test_status_call') and request.node.test_status_call.failed:
        if page_ref:
            try:
                directory = "reports/screenshots/failed/"
                if not os.path.exists(directory):
                    os.makedirs(directory)
                time_string = time.strftime("%Y%m%d-%H%M%S")
                screenshot_name = f"screenshot_{request.node.name}_failed_{time_string}.png"
                page_ref.screenshot(path=directory + screenshot_name, full_page=True)
                logger.info(f"Failure screenshot saved: {directory + screenshot_name}")
            except Exception as e:
                logger.warning(f"Could not take screenshot: {e}")
