"""
Shared Fixtures for DemoQA BookStore Playwright BDD Tests
Provides browser, page, and context management for BDD scenarios.
"""
import pytest

from collab.core.utils.config_reader import ConfigReader
from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.base.base_page_playwright import BasePagePlaywright
from collab.ui.utils.playwright_manager import PlaywrightManager


@pytest.fixture(scope='session')
def playwright_manager():
    """Session-level unified PlaywrightManager instance."""
    manager = PlaywrightManager.get_instance()
    manager.start()
    yield manager
    manager.dispose()
    PlaywrightManager.reset_instance()


@pytest.fixture(scope='session')
def logger():
    """Session-level framework logger."""
    log = LoggerFactory.get_logger("BOOKSTORE_BDD")
    log.info("=" * 80)
    log.info("BOOKSTORE BDD TEST SESSION STARTED")
    log.info("=" * 80)
    yield log
    log.info("=" * 80)
    log.info("BOOKSTORE BDD TEST SESSION COMPLETED")
    log.info("=" * 80)


@pytest.fixture(scope='session')
def prop(logger):
    """Load framework configuration properties."""
    logger.info("Loading configuration properties")
    ConfigReader.load_all_configs()
    logger.info("Configuration loaded successfully")
    return ConfigReader


@pytest.fixture(scope='function')
def playwright_browser_context(playwright_manager, prop, logger):
    """Function-level Playwright browser context."""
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
    
    headless = str(headless_mode).lower() == 'true'
    slow_mo_value = int(slow_mo) if slow_mo else 0
    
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


@pytest.fixture
def page(playwright_browser_context, logger):
    """Function-level page instance."""
    return playwright_browser_context['page']


@pytest.fixture
def browser(playwright_browser_context):
    """Browser instance."""
    return playwright_browser_context['browser']


@pytest.fixture
def context(playwright_browser_context):
    """Browser context."""
    return playwright_browser_context['context']


@pytest.fixture
def base_page(page, logger):
    """Framework BasePagePlaywright instance."""
    return BasePagePlaywright(page)


@pytest.fixture
def test_data(logger):
    """Dictionary to store test data between BDD steps."""
    return {}


def pytest_bdd_step_error(request, feature, scenario, step, step_func, step_func_args, exception):
    """Called when a BDD step fails."""
    log = LoggerFactory.get_logger("BOOKSTORE_BDD")
    log.error("=" * 80)
    log.error(f"STEP FAILED: {step.keyword} {step.name}")
    log.error(f"Feature: {feature.name}")
    log.error(f"Scenario: {scenario.name}")
    log.error(f"Error: {exception}")
    log.error("=" * 80)


def pytest_bdd_before_scenario(request, feature, scenario):
    """Called before each scenario execution."""
    log = LoggerFactory.get_logger("BOOKSTORE_BDD")
    log.info("=" * 80)
    log.info(f"SCENARIO STARTED: {scenario.name}")
    log.info(f"Feature: {feature.name}")
    log.info("=" * 80)


def pytest_bdd_after_scenario(request, feature, scenario):
    """Called after each scenario execution."""
    log = LoggerFactory.get_logger("BOOKSTORE_BDD")
    log.info("=" * 80)
    log.info(f"SCENARIO COMPLETED: {scenario.name}")
    log.info("=" * 80)
