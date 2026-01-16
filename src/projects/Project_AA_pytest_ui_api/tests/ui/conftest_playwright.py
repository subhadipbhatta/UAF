"""
Shared Fixtures for Playwright Tests
"""
import os
import time
import pytest

from collab.core.utils.config_reader import ConfigReader
from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.utils.playwright_browser import PlaywrightBrowser

logger = LoggerFactory.get_logger("TEST")


# --------------------------------
# Fixture - page - Playwright page object
# --------------------------------
@pytest.fixture()
def page(prop):
    """
    Initialize and return Playwright page object.
    Yields page object and handles cleanup after test.
    """
    logger.info('Initializing Playwright browser.')
    
    browser_context = PlaywrightBrowser.get_page({
        "browser": prop.common.get("browser", 'test.playwright.browser'),
        "environment": prop.common.get("browser", 'test.environment'),
        "headless": prop.common.get("browser", "test.playwright.headless")
    })
    
    page_obj = browser_context['page']
    
    # Set default timeout if configured
    default_timeout = prop.common.get("waits", 'test.wait.default')
    if default_timeout:
        page_obj.set_default_timeout(float(default_timeout) * 1000)  # Convert to milliseconds
    
    logger.info("Playwright page initialized")
    
    yield page_obj
    
    logger.info('Closing Playwright browser.')
    PlaywrightBrowser.close_browser(browser_context)
    logger.info("Playwright browser closed.")


# --------------------------------
# Fixture - prop - Properties file fixture
# --------------------------------
@pytest.fixture(scope='session')
def prop():
    """
    Load configuration properties.
    Shared across the entire test session.
    """
    logger.info("Loading properties")
    # Read the properties files
    ConfigReader.load_all_configs()
    # Return properties so it can be used
    return ConfigReader


# --------------------------------
# Hook Implementation for reporting and screenshots
# --------------------------------
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to capture test results for screenshot handling.
    """
    outcome = yield
    rep = outcome.get_result()

    # set a report attribute for each phase of a call
    setattr(item, "test_status_" + rep.when, rep)


# --------------------------------
# Fixture - Screenshot handling for Playwright
# --------------------------------
@pytest.fixture(scope="function", autouse=True)
def take_screenshot_playwright(request, prop, page):
    """
    Automatically take screenshots on test failure or success based on configuration.
    """
    yield
    
    # checking if setup was passed
    if request.node.test_status_setup.passed:
        # getting screen shot flag
        screenshot_config = prop.common.get("screenshots", "test.screenshot.capture")
        time_string = ""
        
        # preparing time string to use in screen shot name
        if prop.common.get("screenshots", "test.screenshot.appendtimestring") == "true":
            time_string = time.strftime("%Y%m%d-%H%M%S")

        # Screen shot saving for failed case
        if request.node.test_status_call.failed and (screenshot_config == "failed" or screenshot_config == "all"):
            logger.info("taking failed screen shot")
            status = "failed"
            directory = prop.common.get("screenshots", "test.screenshot.directory") + status + "/"
            screenshot_name = "screenshot_pw_" + request.node.name + "_" + status + "_" + time_string + ".png"
            
            if not os.path.exists(directory):
                os.makedirs(directory)
            
            page.screenshot(path=directory + screenshot_name, full_page=True)
            logger.info(f"Screenshot saved: {directory + screenshot_name}")

        # Screen shot saving for Passed case
        elif request.node.test_status_call.passed and (screenshot_config == "passed" or screenshot_config == "all"):
            logger.info("taking passed screen shot")
            status = "passed"
            directory = prop.common.get("screenshots", "test.screenshot.directory") + "/"
            screenshot_name = "screenshot_pw_" + request.node.name + "_" + status + "_" + time_string + ".png"
            
            if not os.path.exists(directory):
                os.makedirs(directory)
            
            page.screenshot(path=directory + screenshot_name, full_page=True)
            logger.info(f"Screenshot saved: {directory + screenshot_name}")
