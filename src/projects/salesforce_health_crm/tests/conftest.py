"""
Shared Fixtures for Playwright BDD Tests
Provides browser, page, and context management for BDD scenarios.
"""
import os
import sys
import pytest

# CRITICAL: Set the working directory to the project directory for config loading
# This ensures ConfigReader finds the configuration files correctly
PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(PROJECT_DIR)

# Add framework src to path
framework_src = os.path.abspath(os.path.join(PROJECT_DIR, '..', '..', '..'))
if framework_src not in sys.path:
    sys.path.insert(0, framework_src)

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
    log = LoggerFactory.get_logger("BDD_TEST")
    log.info("=" * 80)
    log.info("BDD TEST SESSION STARTED")
    log.info("=" * 80)
    yield log
    log.info("=" * 80)
    log.info("BDD TEST SESSION COMPLETED")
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
    
    # Persistent profile (reuses cookies/localStorage between runs)
    # NOTE: Playwright does NOT support `user_data_dir` on BrowserType.launch().
    # To reuse a profile, you must use `launch_persistent_context(user_data_dir, ...)`.
    user_data_dir = os.path.join(PROJECT_DIR, "playwright_user_data")
    os.makedirs(user_data_dir, exist_ok=True)

    browser_type_lower = (browser_name or "chromium").lower()
    if browser_type_lower not in ("chromium", "chrome"):
        raise ValueError(
            f"Persistent user profile is only supported for Chromium/Chrome in this project fixture. "
            f"Got browser={browser_name!r}."
        )

    launch_options = {
        "headless": headless,
        "slow_mo": slow_mo_value,
    }
    if not headless:
        launch_options["viewport"] = None
        launch_options["args"] = ["--start-maximized"]

    context = playwright_manager.playwright.chromium.launch_persistent_context(
        user_data_dir=user_data_dir,
        **launch_options,
    )
    page = context.new_page()
    
    browser_context = {
        'playwright': playwright_manager.playwright,
        'browser': context.browser,
        'context': context,
        'page': page
    }
    logger.info("Playwright browser initialized")
    
    yield browser_context
    
    logger.info("Closing Playwright browser")
    try:
        page.close()
        # Closing a persistent context closes the underlying browser.
        context.close()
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
    log = LoggerFactory.get_logger("BDD_TEST")
    log.error(f"STEP FAILED: {step.keyword} {step.name}")
    log.error(f"Feature: {feature.name}, Scenario: {scenario.name}")
    log.error(f"Error: {exception}")


def pytest_bdd_before_scenario(request, feature, scenario):
    """Called before each scenario execution."""
    log = LoggerFactory.get_logger("BDD_TEST")
    log.info(f"SCENARIO STARTED: {scenario.name}")


def pytest_bdd_after_scenario(request, feature, scenario):
    """Called after each scenario execution."""
    log = LoggerFactory.get_logger("BDD_TEST")
    log.info(f"SCENARIO COMPLETED: {scenario.name}")
