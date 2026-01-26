"""
Shared Fixtures for SauceDemo Playwright BDD Tests
Provides browser, page, and context management for BDD scenarios.
Integrates with the framework's logger, config, and Playwright wrappers.
"""
import pytest

from collab.core.utils.config_reader import ConfigReader
from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.base.base_page_playwright import BasePagePlaywright
from collab.ui.utils.playwright_manager import PlaywrightManager


# --------------------------------
# Fixture - playwright_manager - UNIFIED Playwright Manager for ALL tests
# --------------------------------
@pytest.fixture(scope='session')
def playwright_manager():
    """
    Session-level unified PlaywrightManager instance.
    Provides browser functionality from a single Playwright instance.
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
    log = LoggerFactory.get_logger("SAUCEDEMO_BDD")
    log.info("=" * 80)
    log.info("SAUCEDEMO BDD TEST SESSION STARTED")
    log.info("=" * 80)
    yield log
    log.info("=" * 80)
    log.info("SAUCEDEMO BDD TEST SESSION COMPLETED")
    log.info("=" * 80)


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
    
    # Use PlaywrightManager to launch browser
    browser = playwright_manager.launch_browser(
        browser_type=browser_name or 'chromium',
        headless=headless,
        slow_mo=slow_mo_value,
        name=f"browser_{id(logger)}"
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
    """
    log = LoggerFactory.get_logger("SAUCEDEMO_BDD")
    log.error("=" * 80)
    log.error(f"STEP FAILED: {step.keyword} {step.name}")
    log.error(f"Feature: {feature.name}")
    log.error(f"Scenario: {scenario.name}")
    log.error(f"Error: {exception}")
    log.error("=" * 80)


def pytest_bdd_before_scenario(request, feature, scenario):
    """
    Called before each scenario execution.
    """
    log = LoggerFactory.get_logger("SAUCEDEMO_BDD")
    log.info("=" * 80)
    log.info(f"SCENARIO STARTED: {scenario.name}")
    log.info(f"Feature: {feature.name}")
    log.info("=" * 80)


def pytest_bdd_after_scenario(request, feature, scenario):
    """
    Called after each scenario execution.
    """
    log = LoggerFactory.get_logger("SAUCEDEMO_BDD")
    log.info("=" * 80)
    log.info(f"SCENARIO COMPLETED: {scenario.name}")
    log.info("=" * 80)
