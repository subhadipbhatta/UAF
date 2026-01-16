"""
Shared Fixtures
Supports both Selenium and Playwright based on configuration setting: test.ui.automation.tool
"""
import os
import time
import pytest

from collab.core.utils.config_reader import ConfigReader
from collab.core.utils.logger_factory import LoggerFactory

logger = LoggerFactory.get_logger("TEST")


def get_automation_tool(prop):
    """
    Get the configured UI automation tool from config.
    Returns 'selenium' or 'playwright', defaults to 'selenium' if not configured.
    """
    try:
        tool = prop.common.get("browser", 'test.ui.automation.tool')
        if tool and tool.lower() in ['selenium', 'playwright']:
            return tool.lower()
    except Exception:
        pass
    return 'selenium'  # Default to selenium for backward compatibility


# --------------------------------
# Fixture - driver  - it will provide the driver object (Selenium only)
# --------------------------------
@pytest.fixture()
def driver(prop):
    """
    Selenium WebDriver fixture.
    Only initialized if test.ui.automation.tool = selenium
    """
    automation_tool = get_automation_tool(prop)
    if automation_tool != 'selenium':
        pytest.skip(f"Skipping Selenium fixture - automation tool is set to '{automation_tool}'")
    
    from collab.ui.utils.browser import Browser
    
    # get WebDrivers
    logger.info('Initializing Selenium browser.')
    driver = Browser.get_driver(
        {"browser": prop.common.get("browser", 'test.browser'),
         "environment": prop.common.get("browser", 'test.environment'),
         "headless": prop.common.get("browser", "test.browser.headless")})

    driver.implicitly_wait(prop.common.get("waits", 'test.wait.default'))

    logger.info("Initializing application")

    # #load base url
    # driver.get(prop.environment_prop["test.baseURI1.homepage"].data)
    yield driver

    logger.info('Quiting browser.')
    driver.quit()
    logger.info("Ending application.")
    del driver


# --------------------------------
# Fixture - page - Playwright page object (Playwright only)
# --------------------------------
@pytest.fixture()
def page(prop):
    """
    Playwright Page fixture.
    Only initialized if test.ui.automation.tool = playwright
    """
    automation_tool = get_automation_tool(prop)
    if automation_tool != 'playwright':
        pytest.skip(f"Skipping Playwright fixture - automation tool is set to '{automation_tool}'")
    
    from collab.ui.utils.playwright_browser import PlaywrightBrowser
    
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
# Fixture - prop - Properties file fixture to get details from properties files.
# --------------------------------
@pytest.fixture(scope='session')
def prop():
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
    outcome = yield
    rep = outcome.get_result()

    # set a report attribute for each phase of a call, which can
    # be "setup", "call", "teardown"
    setattr(item, "test_status_" + rep.when, rep)


# --------------------------------
# Fixture - Screen shot Taking (Unified for Selenium and Playwright)
# --------------------------------
@pytest.fixture(scope="function", autouse=True)
def take_screenshot_as_per_status(request, prop):
    """
    Automatically take screenshots based on test status.
    Works with both Selenium and Playwright based on configuration.
    Note: Screenshots are taken before browser/page teardown.
    """
    automation_tool = get_automation_tool(prop)
    
    yield
    
    # After test execution, try to get fixture references for screenshots
    driver_ref = None
    page_ref = None
    
    try:
        if automation_tool == 'playwright' and 'page' in request.fixturenames:
            page_ref = request.getfixturevalue('page')
        elif automation_tool == 'selenium' and 'driver' in request.fixturenames:
            driver_ref = request.getfixturevalue('driver')
    except Exception:
        pass  # Fixtures may have been torn down already
    
    # checking if setup was passed
    if request.node.test_status_setup.passed:
        # getting screen shot flag
        screenshot_config = prop.common.get("screenshots", "test.screenshot.capture")
        time_string = ""
        # preparing time string to use in screen shot name.
        if prop.common.get("screenshots", "test.screenshot.appendtimestring") == "true":
            time_string = time.strftime("%Y%m%d-%H%M%S")

        # Screen shot saving for failed case.
        if request.node.test_status_call.failed and (screenshot_config == "failed" or screenshot_config == "all"):
            logger.info("taking failed screen shot")
            status = "failed"
            directory = prop.common.get("screenshots", "test.screenshot.directory") + status + "/"
            
            try:
                if automation_tool == 'playwright':
                    # Use Playwright screenshot
                    page = page_ref if page_ref else request.getfixturevalue('page')
                    screenshot_name = "screenshot_pw_" + request.node.name + "_" + status + "_" + time_string + ".png"
                    if not os.path.exists(directory):
                        os.makedirs(directory)
                    page.screenshot(path=directory + screenshot_name, full_page=True)
                    logger.info(f"Screenshot saved: {directory + screenshot_name}")
                else:
                    # Use Selenium screenshot
                    driver = driver_ref if driver_ref else request.getfixturevalue('driver')
                    screenshot_name = "screenshot_" + request.node.name + "_" + status + "_" + time_string + ".png"
                    if not os.path.exists(directory):
                        os.makedirs(directory)
                    driver.save_screenshot(directory + screenshot_name)
                    logger.info(f"Screenshot saved: {directory + screenshot_name}")
            except Exception as e:
                logger.warning(f"Could not take screenshot: {e}")

        # Screen shot saving for Passed case.
        elif request.node.test_status_call.passed and (screenshot_config == "passed" or screenshot_config == "all"):
            logger.info("taking passed screen shot")
            status = "passed"
            directory = prop.common.get("screenshots", "test.screenshot.directory") + "/"
            
            try:
                if automation_tool == 'playwright':
                    # Use Playwright screenshot
                    page = page_ref if page_ref else request.getfixturevalue('page')
                    screenshot_name = "screenshot_pw_" + request.node.name + "_" + status + "_" + time_string + ".png"
                    if not os.path.exists(directory):
                        os.makedirs(directory)
                    page.screenshot(path=directory + screenshot_name, full_page=True)
                    logger.info(f"Screenshot saved: {directory + screenshot_name}")
                else:
                    # Use Selenium screenshot
                    driver = driver_ref if driver_ref else request.getfixturevalue('driver')
                    screenshot_name = "screenshot_" + request.node.name + "_" + status + "_" + time_string + ".png"
                    if not os.path.exists(directory):
                        os.makedirs(directory)
                    driver.save_screenshot(directory + screenshot_name)
                    logger.info(f"Screenshot saved: {directory + screenshot_name}")
            except Exception as e:
                logger.warning(f"Could not take screenshot: {e}")
