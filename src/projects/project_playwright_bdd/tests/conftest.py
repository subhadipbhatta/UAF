"""
Shared Fixtures for Playwright BDD Tests
Provides browser, page, and context management for BDD scenarios.
Integrates with the framework's logger, config, and Playwright wrappers.

Uses the UNIFIED PlaywrightManager for both UI and API testing.
"""
import pytest

from collab.core.utils.config_reader import ConfigReader
from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.base.base_page_playwright import BasePagePlaywright
from collab.ui.utils.playwright_manager import PlaywrightManager, PlaywrightAPIContextAdapter
from collab.restapi.request.playwright_wrapper import PlaywrightAPIWrapper
from collab.restapi.request.playwright_kwargs import PlaywrightRequestKwargs
from collab.restapi.response.playwright_response_history import PlaywrightHistory
from collab.restapi.request.request_env import RequestEnv


# --------------------------------
# Fixture - playwright_manager - UNIFIED Playwright Manager for ALL tests
# --------------------------------
@pytest.fixture(scope='session')
def playwright_manager():
    """
    Session-level unified PlaywrightManager instance.
    Provides BOTH browser (UI) and API functionality from a single Playwright instance.
    This eliminates asyncio loop conflicts when running UI and API tests together.
    """
    manager = PlaywrightManager.get_instance()
    manager.start()
    yield manager
    manager.dispose()
    PlaywrightManager.reset_instance()


# --------------------------------
# Fixture - logger - Framework Logger
# --------------------------------
@pytest.fixture(scope='session')
def logger():
    """
    Session-level framework logger.
    """
    logger = LoggerFactory.get_logger("BDD_TEST")
    logger.info("=" * 80)
    logger.info("BDD TEST SESSION STARTED")
    logger.info("=" * 80)
    yield logger
    logger.info("=" * 80)
    logger.info("BDD TEST SESSION COMPLETED")
    logger.info("=" * 80)


# --------------------------------
# Fixture - prop - Framework Configuration
# --------------------------------
@pytest.fixture(scope='session')
def prop(logger):
    """
    Load framework configuration properties.
    Shared across the entire test session.
    """
    logger.info("Loading configuration properties")
    ConfigReader.load_all_configs()
    logger.info("Configuration loaded successfully")
    return ConfigReader


# --------------------------------
# Fixture - playwright_browser_context - Uses PlaywrightManager
# --------------------------------
@pytest.fixture(scope='function')
def playwright_browser_context(playwright_manager, prop, logger):
    """
    Function-level Playwright browser context using the unified PlaywrightManager.
    Uses sync API for compatibility with pytest-bdd step execution.
    """
    logger.info("Initializing Playwright browser via PlaywrightManager")
    
    try:
        browser_name = prop.environment.get("browser", 'browser')
    except:
        browser_name = "chromium"
    
    try:
        headless_mode = prop.environment.get("browser", "headless")
    except:
        headless_mode = "false"
    
    try:
        slow_mo = prop.environment.get("browser", "slow_mo")
    except:
        slow_mo = "0"
    
    logger.info(f"Browser config - browser: {browser_name}, headless: {headless_mode}, slow_mo: {slow_mo}")
    
    # Parse config values
    headless = str(headless_mode).lower() == 'true'
    slow_mo_value = int(slow_mo) if slow_mo else 0
    
    # Use PlaywrightManager to launch browser - create new instances for each test
    browser = playwright_manager.launch_browser(
        browser_type=browser_name or 'chromium',
        headless=headless,
        slow_mo=slow_mo_value,
        name=f"browser_{id(logger)}"  # Unique name per test
    )
    
    context_options = {}
    if not headless:
        context_options["viewport"] = None
        context_options["no_viewport"] = True
    
    context = browser.new_context(**context_options)
    page = context.new_page()
    
    browser_context = {
        'playwright': playwright_manager.playwright,
        'browser': browser,
        'context': context,
        'page': page
    }
    logger.info("Playwright browser initialized")
    
    yield browser_context
    
    logger.info("Closing Playwright browser")
    try:
        page.close()
        context.close()
        browser.close()
    except Exception as e:
        logger.warning(f"Error closing browser resources: {e}")
    logger.info("Playwright browser closed")


# --------------------------------
# Fixture - page - Page instance from framework
# --------------------------------
@pytest.fixture
def page(playwright_browser_context, logger):
    """
    Function-level page instance from framework's browser context.
    """
    logger.debug("Getting page from browser context")
    return playwright_browser_context['page']


# --------------------------------
# Fixture - browser - Browser instance from framework
# --------------------------------
@pytest.fixture
def browser(playwright_browser_context):
    """
    Browser instance from framework's browser context.
    """
    return playwright_browser_context['browser']


# --------------------------------
# Fixture - context - Browser context from framework
# --------------------------------
@pytest.fixture
def context(playwright_browser_context):
    """
    Browser context from framework's browser context.
    """
    return playwright_browser_context['context']


# --------------------------------
# Fixture - playwright_instance - Playwright instance from framework
# --------------------------------
@pytest.fixture
def playwright_instance(playwright_browser_context):
    """
    Playwright instance from framework's browser context.
    """
    return playwright_browser_context['playwright']


# --------------------------------
# Fixture - base_page - Framework Base Page
# --------------------------------
@pytest.fixture
def base_page(page, logger):
    """
    Framework BasePagePlaywright instance.
    Provides access to common page actions and verifications.
    """
    logger.debug("Creating BasePagePlaywright instance")
    return BasePagePlaywright(page)


# --------------------------------
# Fixture - playwright_api_context - Playwright API context using PlaywrightManager
# --------------------------------
@pytest.fixture(scope='session')
def playwright_api_context(playwright_manager, prop, logger):
    """
    Session-level Playwright API context using the unified PlaywrightManager.
    Uses the same Playwright instance as browser tests.
    """
    logger.info('Initializing Playwright API context via PlaywrightManager')
    
    # Get base URL from config
    base_url = None
    try:
        base_url = prop.environment.get("urls", "test.baseURI3.jsonplaceholder")
    except Exception as e:
        logger.warning(f"Could not load API base URL from config: {e}")
    
    # Add proper headers to avoid 403 errors from APIs
    extra_headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "application/json",
        "Content-Type": "application/json"
    }
    
    # Create API context using PlaywrightManager
    api_context = playwright_manager.create_api_context(
        name="default",
        base_url=base_url,
        extra_http_headers=extra_headers,
        ignore_https_errors=True,
        timeout=30000
    )
    
    logger.info("Playwright API context initialized")
    
    # Create adapter for backwards compatibility with PlaywrightAPIWrapper
    adapter = PlaywrightAPIContextAdapter(playwright_manager)
    adapter._is_initialized = True
    
    yield adapter
    
    logger.info('Disposing Playwright API context')
    # Don't dispose - the manager handles cleanup at session end


# --------------------------------
# Fixture - playwright_api_client - Playwright API wrapper
# --------------------------------
@pytest.fixture
def playwright_api_client(playwright_api_context, logger):
    """
    Function-level Playwright API client.
    Uses the session-level context for better performance.
    """
    logger.debug("Creating Playwright API client")
    api_client = PlaywrightAPIWrapper(context_manager=playwright_api_context)
    return api_client


# --------------------------------
# Fixture - playwright_req_kwargs - Request parameters builder
# --------------------------------
@pytest.fixture(scope='session')
def playwright_req_kwargs():
    """
    Session-level request kwargs builder.
    """
    return PlaywrightRequestKwargs()


# --------------------------------
# Fixture - playwright_history - API history tracker
# --------------------------------
@pytest.fixture(scope='session')
def playwright_history():
    """
    Session-level API history tracker.
    """
    return PlaywrightHistory


# --------------------------------
# Fixture - api_env - API environment variables
# --------------------------------
@pytest.fixture(scope='session')
def api_env():
    """
    Session-level API environment variables.
    """
    return RequestEnv()


# --------------------------------
# Fixture - authenticated_context - Authenticated browser context
# --------------------------------
@pytest.fixture
def authenticated_context(browser, browser_context_args, prop, logger):
    """
    Browser context with authentication state.
    Logs in and saves the session for reuse.
    """
    logger.info("Creating authenticated browser context")
    context = browser.new_context(**browser_context_args)
    page = context.new_page()
    
    # Perform login - update with your login URL and credentials
    try:
        login_url = prop.environment.get("urls", "test.baseURI1.homepage") + "/login"
        logger.info(f"Logging in at {login_url}")
        page.goto(login_url)
        page.fill('input[name="username"]', 'testuser')
        page.fill('input[name="password"]', 'password123')
        page.click('input[type="submit"]')
        page.wait_for_load_state('networkidle')
        logger.info("Login successful")
    except Exception as e:
        logger.warning(f"Could not perform login: {e}")
    
    page.close()
    yield context
    logger.info("Closing authenticated context")
    context.close()


# --------------------------------
# Fixture - authenticated_page - Authenticated page
# --------------------------------
@pytest.fixture
def authenticated_page(authenticated_context, logger):
    """
    Page instance with authenticated session.
    """
    logger.debug("Creating authenticated page")
    page = authenticated_context.new_page()
    yield page
    logger.debug("Closing authenticated page")
    page.close()


# --------------------------------
# Fixture - test_data - Test data storage
# --------------------------------
@pytest.fixture
def test_data(logger):
    """
    Dictionary to store test data between BDD steps.
    """
    logger.debug("Initializing test data storage")
    return {}


# --------------------------------
# Pytest BDD Hooks for reporting
# --------------------------------
def pytest_bdd_step_error(request, feature, scenario, step, step_func, step_func_args, exception):
    """
    Called when a BDD step fails.
    Custom error handling and logging.
    """
    logger = LoggerFactory.get_logger("BDD_TEST")
    logger.error("=" * 80)
    logger.error(f"STEP FAILED: {step.keyword} {step.name}")
    logger.error(f"Feature: {feature.name}")
    logger.error(f"Scenario: {scenario.name}")
    logger.error(f"Error: {exception}")
    logger.error("=" * 80)


def pytest_bdd_before_scenario(request, feature, scenario):
    """
    Called before each scenario execution.
    """
    logger = LoggerFactory.get_logger("BDD_TEST")
    logger.info("=" * 80)
    logger.info(f"SCENARIO STARTED: {scenario.name}")
    logger.info(f"Feature: {feature.name}")
    logger.info("=" * 80)


def pytest_bdd_after_scenario(request, feature, scenario):
    """
    Called after each scenario execution.
    """
    logger = LoggerFactory.get_logger("BDD_TEST")
    logger.info("=" * 80)
    logger.info(f"SCENARIO COMPLETED: {scenario.name}")
    logger.info("=" * 80)


def pytest_bdd_step_func_lookup_error(request, feature, scenario, step, exception):
    """
    Called when a step definition cannot be found.
    """
    logger = LoggerFactory.get_logger("BDD_TEST")
    logger.error("=" * 80)
    logger.error(f"STEP DEFINITION NOT FOUND: {step.keyword} {step.name}")
    logger.error(f"Feature: {feature.name}")
    logger.error(f"Scenario: {scenario.name}")
    logger.error("=" * 80)
