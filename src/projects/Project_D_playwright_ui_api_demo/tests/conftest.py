"""
Shared Fixtures for Playwright UI + API Demo Project
Demonstrates integration of Playwright UI automation and API testing.
"""
# Force Playwright to use sync API mode - MUST be first!
import os
os.environ["PLAYWRIGHT_PYTHON_LOOP"] = "sync"

# Also install nest_asyncio to handle any lingering async loops
try:
    import nest_asyncio
    nest_asyncio.apply()
except ImportError:
    pass

import time
import pytest

from collab.core.utils.config_reader import ConfigReader
from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.utils.playwright_browser import PlaywrightBrowser
from collab.restapi.request.playwright_wrapper import PlaywrightAPIContext, PlaywrightAPIWrapper
from collab.restapi.request.playwright_kwargs import PlaywrightRequestKwargs
from collab.restapi.response.playwright_response_history import PlaywrightHistory
from collab.restapi.request.request_env import RequestEnv


# --------------------------------
# Fixture - prop - Properties file fixture
# --------------------------------
@pytest.fixture(scope='session')
def prop():
    """
    Load configuration properties.
    Shared across the entire test session.
    """
    logger = LoggerFactory.get_logger("TEST")
    logger.info("Loading properties")
    ConfigReader.load_all_configs()
    return ConfigReader


# --------------------------------
# Fixture - playwright_api_context - Playwright API context manager
# --------------------------------
@pytest.fixture(scope='session')
def playwright_api_context(prop):
    """
    Session-level Playwright API context.
    Shared across all API tests for better performance.
    """
    logger = LoggerFactory.get_logger("TEST")
    logger.info('Initializing Playwright API context.')
    
    context_manager = PlaywrightAPIContext()
    
    # Initialize with base URL if configured
    base_url = None
    try:
        base_url = prop.environment.get("urls", "test.baseURI2.api")
    except:
        pass
    
    context_manager.initialize(
        base_url=base_url,
        timeout=30000  # 30 seconds default timeout
    )
    
    logger.info("Playwright API context initialized")
    
    yield context_manager
    
    logger.info('Disposing Playwright API context.')
    context_manager.dispose()
    logger.info("Playwright API context disposed.")


# --------------------------------
# Fixture - playwright_api_client - Playwright API wrapper
# --------------------------------
@pytest.fixture()
def playwright_api_client(playwright_api_context):
    """
    Function-level Playwright API client.
    Uses the session-level context for better performance.
    """
    logger = LoggerFactory.get_logger("TEST")
    api_client = PlaywrightAPIWrapper(context_manager=playwright_api_context)
    logger.debug("Playwright API client created")
    yield api_client


# --------------------------------
# Fixture - playwright_req_kwargs - Request parameters builder
# --------------------------------
@pytest.fixture(scope='session')
def playwright_req_kwargs():
    """
    Session-level request kwargs builder.
    """
    yield PlaywrightRequestKwargs()


# --------------------------------
# Fixture - playwright_history - API history tracker
# --------------------------------
@pytest.fixture(scope='session')
def playwright_history():
    """
    Session-level API history tracker.
    """
    yield PlaywrightHistory


# --------------------------------
# Fixture - api_env - API environment variables
# --------------------------------
@pytest.fixture(scope='session')
def api_env():
    """
    Session-level API environment variables.
    """
    env = RequestEnv()
    yield env


# --------------------------------
# Fixture - logger - Logger instance
# --------------------------------
@pytest.fixture(scope='session')
def logger():
    """
    Session-level logger.
    """
    logger = LoggerFactory.get_logger("TEST")
    yield logger


# --------------------------------
# Fixture - config - Configuration reader
# --------------------------------
@pytest.fixture(scope='session')
def config(prop):
    """
    Session-level configuration reader.
    """
    yield prop


# --------------------------------
# Fixture - page - Playwright UI page object
# --------------------------------
@pytest.fixture()
def page(prop, playwright_api_context):
    """
    Initialize and return Playwright page object for UI automation.
    Reuses the existing Playwright instance from playwright_api_context to avoid async loop conflicts.
    Yields page object and handles cleanup after test.
    """
    logger = LoggerFactory.get_logger("TEST")
    logger.info('Initializing Playwright browser for UI automation.')
    
    # Reuse the existing Playwright instance from the API context
    playwright_instance = playwright_api_context.playwright
    
    # Get browser settings
    browser_name = prop.common.get("browser", 'test.playwright.browser')
    headless = prop.common.get("browser", "test.playwright.headless") == "true"
    
    # Launch options
    launch_options = {
        "headless": headless,
    }
    
    # Add additional options for non-headless mode
    if not headless:
        launch_options["args"] = ["--start-maximized"]
    
    # Select and launch browser using existing Playwright instance
    if browser_name == "chromium" or browser_name == "chrome":
        browser = playwright_instance.chromium.launch(**launch_options)
    elif browser_name == "firefox":
        browser = playwright_instance.firefox.launch(**launch_options)
    elif browser_name == "webkit":
        browser = playwright_instance.webkit.launch(**launch_options)
    else:
        browser = playwright_instance.chromium.launch(**launch_options)
    
    # Create context with viewport settings
    context_options = {}
    if not headless:
        context_options["viewport"] = None  # Use full window size
        context_options["no_viewport"] = True
    
    context = browser.new_context(**context_options)
    page_obj = context.new_page()
    
    # Set default timeout if configured
    default_timeout = prop.common.get("waits", 'test.wait.default')
    if default_timeout:
        page_obj.set_default_timeout(float(default_timeout) * 1000)  # Convert to milliseconds
    
    logger.info("Playwright page initialized")
    
    yield page_obj
    
    logger.info('Closing Playwright browser.')
    # Close page, context, and browser
    try:
        page_obj.close()
        context.close()
        browser.close()
    except Exception as e:
        logger.warning(f"Error during browser cleanup: {e}")
    logger.info("Playwright browser closed.")


# --------------------------------
# Fixture - shared_auth_state - Shared authentication state between UI and API
# --------------------------------
@pytest.fixture(scope='function')
def shared_auth_state():
    """
    Shared authentication state for UI and API tests.
    Demonstrates how to share cookies/storage between UI and API.
    """
    from collab.restapi.request.playwright_auth import PlaywrightAuth
    
    auth = PlaywrightAuth()
    yield auth
    
    # Cleanup
    auth.clear_auth()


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
# Fixture - Screenshot handling for Playwright UI
# --------------------------------
@pytest.fixture(scope="function", autouse=True)
def take_screenshot_playwright(request, prop):
    """
    Automatically take screenshots on test failure or success based on configuration.
    Only takes screenshots if page fixture is available (UI tests).
    """
    yield
    
    # Only take screenshots if this is a UI test (page fixture available)
    # Check if test requested page fixture
    if 'page' in request.fixturenames:
        try:
            # Try to get page fixture (will only work if test uses it)
            page = request.getfixturevalue('page')
        except:
            # Page fixture not available, skip screenshots
            return
    
        # checking if setup was passed
        if hasattr(request.node, 'test_status_setup') and request.node.test_status_setup.passed:
            logger = LoggerFactory.get_logger("TEST")
            
            # getting screen shot flag
            screenshot_config = prop.common.get("screenshots", "test.screenshot.capture")
            time_string = ""
            
            # preparing time string to use in screen shot name
            if prop.common.get("screenshots", "test.screenshot.appendtimestring") == "true":
                time_string = time.strftime("%Y%m%d-%H%M%S")

            # Screen shot saving for failed case
            if hasattr(request.node, 'test_status_call') and request.node.test_status_call.failed and (screenshot_config == "failed" or screenshot_config == "all"):
                logger.info("taking failed screen shot")
                status = "failed"
                directory = prop.common.get("screenshots", "test.screenshot.directory") + status + "/"
                screenshot_name = "screenshot_pw_" + request.node.name + "_" + status + "_" + time_string + ".png"
                
                if not os.path.exists(directory):
                    os.makedirs(directory)
                
                page.screenshot(path=directory + screenshot_name, full_page=True)
                logger.info(f"Screenshot saved: {directory + screenshot_name}")

            # Screen shot saving for Passed case
            elif hasattr(request.node, 'test_status_call') and request.node.test_status_call.passed and (screenshot_config == "passed" or screenshot_config == "all"):
                logger.info("taking passed screen shot")
                status = "passed"
                directory = prop.common.get("screenshots", "test.screenshot.directory") + "/"
                screenshot_name = "screenshot_pw_" + request.node.name + "_" + status + "_" + time_string + ".png"
                
                if not os.path.exists(directory):
                    os.makedirs(directory)
                
                page.screenshot(path=directory + screenshot_name, full_page=True)
                logger.info(f"Screenshot saved: {directory + screenshot_name}")
