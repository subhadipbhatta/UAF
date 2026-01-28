"""
Shared Fixtures for Salesforce Health CRM Playwright BDD Tests
Provides browser, page, and context management for BDD scenarios.
"""
import os
import sys
import pytest
from datetime import datetime

# CRITICAL: Set the working directory to the project directory for config loading
# This ensures ConfigReader finds the configuration files correctly
PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(PROJECT_DIR)

# Add framework src to path (go up to src directory where collab module is)
framework_src = os.path.abspath(os.path.join(PROJECT_DIR, '..', '..'))
if framework_src not in sys.path:
    sys.path.insert(0, framework_src)

# Add project directory to path so pageobjects can be imported
if PROJECT_DIR not in sys.path:
    sys.path.insert(0, PROJECT_DIR)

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
    """Function-level Playwright browser context with session storage."""
    logger.info("Initializing Playwright browser with storage state")
    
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
    
    # Storage state file to persist cookies/session
    storage_dir = os.path.join(PROJECT_DIR, 'browser_data')
    os.makedirs(storage_dir, exist_ok=True)
    storage_state_file = os.path.join(storage_dir, 'auth_state.json')
    
    browser = playwright_manager.launch_browser(
        browser_type=browser_name or 'chromium',
        headless=headless,
        slow_mo=slow_mo_value,
        name=f"browser_{id(logger)}"
    )
    
    context_options = {
        'viewport': None,  # Full screen
        'no_viewport': True  # Allow browser to use its own size
    }
    
    # Load saved storage state if exists
    if os.path.exists(storage_state_file):
        logger.info(f"Loading saved session from: {storage_state_file}")
        context_options['storage_state'] = storage_state_file
    
    context = browser.new_context(**context_options)
    page = context.new_page()
    
    browser_context = {
        'playwright': playwright_manager.playwright,
        'browser': browser,
        'context': context,
        'page': page,
        'storage_state_file': storage_state_file
    }
    logger.info("Playwright browser initialized with storage state support")
    
    yield browser_context
    
    logger.info("Saving session and closing browser")
    try:
        # Save storage state for next run (cookies, localStorage, sessionStorage)
        context.storage_state(path=storage_state_file)
        logger.info(f"Session saved to: {storage_state_file}")
        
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


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to capture page source on test failure."""
    # Execute all other hooks to obtain the report object
    outcome = yield
    rep = outcome.get_result()
    
    # Only capture on test failure during call phase
    if rep.when == "call" and rep.failed:
        try:
            # Get the page from the context fixture
            if hasattr(item, 'funcargs'):
                context = item.funcargs.get('context')
                if context and isinstance(context, dict) and 'page' in context:
                    page = context['page']
                    
                    # Create debug directory if it doesn't exist
                    debug_dir = os.path.join(PROJECT_DIR, 'reports', 'debug')
                    os.makedirs(debug_dir, exist_ok=True)
                    
                    # Generate filename with timestamp
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    test_name = item.name.replace("::", "_").replace("[", "_").replace("]", "")
                    
                    # Save page HTML
                    html_file = os.path.join(debug_dir, f"{test_name}_{timestamp}.html")
                    with open(html_file, 'w', encoding='utf-8') as f:
                        f.write(page.content())
                    
                    # Save screenshot
                    screenshot_file = os.path.join(debug_dir, f"{test_name}_{timestamp}.png")
                    page.screenshot(path=screenshot_file, full_page=True)
                    
                    # Log the URLs and file paths
                    log = LoggerFactory.get_logger("BDD_TEST")
                    log.error(f"TEST FAILED - Page URL: {page.url}")
                    log.error(f"Page HTML saved to: {html_file}")
                    log.error(f"Screenshot saved to: {screenshot_file}")
                    
                    # Print page source snippet for immediate debugging
                    print("\n" + "="*80)
                    print(f"FAILURE DEBUG INFO - URL: {page.url}")
                    print("="*80)
                    
                    # Print visible dialogs/modals in page
                    try:
                        dialogs = page.locator('dialog[role="dialog"]').all()
                        if dialogs:
                            print(f"\nFound {len(dialogs)} dialog(s) in page:")
                            for i, dialog in enumerate(dialogs):
                                is_visible = dialog.is_visible()
                                aria_label = dialog.get_attribute('aria-label')
                                print(f"  Dialog {i+1}: visible={is_visible}, aria-label='{aria_label}'")
                        else:
                            print("\nNo dialogs with role='dialog' found")
                            
                        # Check for Salesforce modals
                        modals = page.locator('div.slds-modal').all()
                        if modals:
                            print(f"\nFound {len(modals)} Salesforce modal(s):")
                            for i, modal in enumerate(modals):
                                is_visible = modal.is_visible()
                                classes = modal.get_attribute('class')
                                print(f"  Modal {i+1}: visible={is_visible}, classes='{classes}'")
                    except Exception as e:
                        print(f"\nError checking for dialogs/modals: {e}")
                    
                    print("="*80 + "\n")
                    
        except Exception as e:
            print(f"Failed to capture page source on error: {e}")
