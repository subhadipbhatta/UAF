"""
Shared Fixtures for Salesforce Opportunity Management Playwright BDD Tests
Provides browser with persistent user profile for session persistence.
"""
import os
import sys
import pytest
from datetime import datetime

# Set working directory to project directory
PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(PROJECT_DIR)

# Add framework src to path
framework_src = os.path.abspath(os.path.join(PROJECT_DIR, '..', '..'))
if framework_src not in sys.path:
    sys.path.insert(0, framework_src)

# Add project directory to path
if PROJECT_DIR not in sys.path:
    sys.path.insert(0, PROJECT_DIR)

from collab.core.utils.config_reader import ConfigReader
from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.base.base_page_playwright import BasePagePlaywright
from collab.ui.utils.playwright_manager import PlaywrightManager

# Import Page Objects
from pageobjects.pw_pages.LoginPage import LoginPage
from pageobjects.pw_pages.SalesforceNavigation import SalesforceNavigation
from pageobjects.pw_pages.OpportunitiesListPage import OpportunitiesListPage
from pageobjects.pw_pages.NewOpportunityModal import NewOpportunityModal
from pageobjects.pw_pages.OpportunityDetailPage import OpportunityDetailPage


@pytest.fixture(scope='session')
def playwright_manager():
    """Session-level PlaywrightManager instance"""
    manager = PlaywrightManager.get_instance()
    manager.start()
    yield manager
    manager.dispose()
    PlaywrightManager.reset_instance()


@pytest.fixture(scope='session')
def logger():
    """Session-level logger"""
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
    """Load configuration properties"""
    logger.info("Loading configuration properties")
    ConfigReader.load_all_configs()
    logger.info("Configuration loaded successfully")
    return ConfigReader


@pytest.fixture(scope='function')
def playwright_browser_context(playwright_manager, prop, logger):
    """CRITICAL: Persistent browser context with user-data-dir"""
    logger.info("Initializing Playwright browser with user-data-dir (persistent profile)")
    
    # Get browser settings from config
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
    
    # CRITICAL: Set up persistent browser profile directory
    user_data_dir = os.path.join(PROJECT_DIR, 'browser_profile')
    os.makedirs(user_data_dir, exist_ok=True)
    
    playwright_manager.ensure_started()
    
    # Get browser type
    browser_type_lower = (browser_name or 'chromium').lower()
    if browser_type_lower in ("chromium", "chrome"):
        browser_type_obj = playwright_manager.playwright.chromium
    elif browser_type_lower == "firefox":
        browser_type_obj = playwright_manager.playwright.firefox
    elif browser_type_lower == "webkit":
        browser_type_obj = playwright_manager.playwright.webkit
    else:
        browser_type_obj = playwright_manager.playwright.chromium
    
    # Launch persistent context with user-data-dir
    context_options = {
        'headless': headless,
        'slow_mo': slow_mo_value,
        'viewport': None,
        'no_viewport': True,
        'args': [
            '--disable-blink-features=AutomationControlled',
            '--no-first-run',
            '--no-default-browser-check'
        ]
    }
    
    logger.info(f"Launching persistent context with profile: {user_data_dir}")
    context = browser_type_obj.launch_persistent_context(
        user_data_dir,
        **context_options
    )
    
    # Get default page
    pages = context.pages
    page = pages[0] if pages else context.new_page()
    
    browser_context = {
        'playwright': playwright_manager.playwright,
        'browser': None,
        'context': context,
        'page': page,
        'user_data_dir': user_data_dir
    }
    logger.info(f"Persistent browser context initialized with profile: {user_data_dir}")
    
    yield browser_context
    
    logger.info("Closing persistent browser context (profile saved automatically)")
    try:
        page.close()
        context.close()
        logger.info(f"Browser closed. Profile persisted in: {user_data_dir}")
    except Exception as e:
        logger.warning(f"Error closing browser resources: {e}")


@pytest.fixture
def page(playwright_browser_context, logger):
    """Get page from browser context"""
    return playwright_browser_context['page']


@pytest.fixture
def browser(playwright_browser_context):
    """Get browser instance"""
    return playwright_browser_context['browser']


@pytest.fixture
def context(playwright_browser_context):
    """Get browser context"""
    return playwright_browser_context['context']


@pytest.fixture
def base_page(page, logger):
    """Framework BasePagePlaywright instance"""
    return BasePagePlaywright(page)


@pytest.fixture
def test_data(logger):
    """Dictionary to store test data between steps"""
    return {}


# ============== PAGE OBJECT FIXTURES ==============

@pytest.fixture
def login_page(page, logger):
    """LoginPage page object instance"""
    logger.info("Initializing LoginPage page object")
    return LoginPage(page)


@pytest.fixture
def salesforce_nav(page, logger):
    """SalesforceNavigation page object instance"""
    logger.info("Initializing SalesforceNavigation page object")
    return SalesforceNavigation(page)


@pytest.fixture
def opportunities_list_page(page, logger):
    """OpportunitiesListPage page object instance"""
    logger.info("Initializing OpportunitiesListPage page object")
    return OpportunitiesListPage(page)


@pytest.fixture
def new_opportunity_modal(page, logger):
    """NewOpportunityModal page object instance"""
    logger.info("Initializing NewOpportunityModal page object")
    return NewOpportunityModal(page)


@pytest.fixture
def opportunity_detail_page(page, logger):
    """OpportunityDetailPage page object instance"""
    logger.info("Initializing OpportunityDetailPage page object")
    return OpportunityDetailPage(page)


# ============== PYTEST BDD HOOKS ==============

def pytest_bdd_step_error(request, feature, scenario, step, step_func, step_func_args, exception):
    """Called when a BDD step fails"""
    log = LoggerFactory.get_logger("BDD_TEST")
    log.error(f"STEP FAILED: {step.keyword} {step.name}")
    log.error(f"Feature: {feature.name}, Scenario: {scenario.name}")
    log.error(f"Error: {exception}")


def pytest_bdd_before_scenario(request, feature, scenario):
    """Called before each scenario"""
    log = LoggerFactory.get_logger("BDD_TEST")
    log.info(f"SCENARIO STARTED: {scenario.name}")


def pytest_bdd_after_scenario(request, feature, scenario):
    """Called after each scenario"""
    log = LoggerFactory.get_logger("BDD_TEST")
    log.info(f"SCENARIO COMPLETED: {scenario.name}")
