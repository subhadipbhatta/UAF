"""
Pytest Configuration and Fixtures for Salesforce Automation
"""

import pytest
from playwright.sync_api import sync_playwright
from pathlib import Path
import sys

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# Add framework src to Python path
framework_src = project_root.parent.parent
sys.path.insert(0, str(framework_src))

from collab.core.utils.config_reader import ConfigReader
from collab.core.utils.logger_factory import LoggerFactory


@pytest.fixture(scope='session')
def logger():
    """Session-level logger"""
    log = LoggerFactory.get_logger("TEST")
    log.info("=" * 80)
    log.info("TEST SESSION STARTED")
    log.info("=" * 80)
    yield log
    log.info("=" * 80)
    log.info("TEST SESSION COMPLETED")
    log.info("=" * 80)


@pytest.fixture(scope='session')
def prop(logger):
    """Load configuration properties"""
    logger.info("Loading configuration properties")
    ConfigReader.load_all_configs()
    logger.info("Configuration loaded successfully")
    return ConfigReader


@pytest.fixture(scope="session")
def browser_type_launch_args():
    """Browser launch arguments"""
    return {
        "headless": False,
        "slow_mo": 0,
        "args": [
            "--start-maximized",
            "--disable-blink-features=AutomationControlled",
        ],
    }


@pytest.fixture(scope="session")
def browser_context_args():
    """Browser context arguments"""
    return {
        "viewport": None,
        "ignore_https_errors": True,
        "record_video_dir": None,
    }


@pytest.fixture(scope="session")
def playwright_instance():
    """Start Playwright instance"""
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright_instance, browser_type_launch_args):
    """
    Launch browser with persistent context for Salesforce automation
    """
    user_data_dir = Path(__file__).parent.parent / "browser_data"
    user_data_dir.mkdir(exist_ok=True)
    
    browser = playwright_instance.chromium.launch_persistent_context(
        user_data_dir=str(user_data_dir),
        **browser_type_launch_args
    )
    
    yield browser
    
    browser.close()


@pytest.fixture(scope="function")
def page(browser):
    """Create a new page for each test"""
    page = browser.new_page()
    page.set_default_timeout(30000)
    
    yield page
    
    page.close()


def pytest_configure(config):
    """Configure pytest"""
    reports_dir = Path(__file__).parent.parent / "reports"
    reports_dir.mkdir(exist_ok=True)
    (reports_dir / "screenshots").mkdir(exist_ok=True)
    (reports_dir / "videos").mkdir(exist_ok=True)
    (reports_dir / "logs").mkdir(exist_ok=True)


def pytest_runtest_makereport(item, call):
    """Add screenshot on test failure"""
    if call.when == "call" and call.excinfo is not None:
        try:
            page = item.funcargs.get("page")
            if page:
                screenshot_dir = Path(__file__).parent.parent / "reports" / "screenshots"
                screenshot_path = screenshot_dir / f"{item.name}_failure.png"
                page.screenshot(path=str(screenshot_path), full_page=True)
                print(f"\nScreenshot saved: {screenshot_path}")
        except Exception as e:
            print(f"\nFailed to capture screenshot: {e}")


def pytest_bdd_before_scenario(request, feature, scenario):
    """Hook called before each BDD scenario"""
    print(f"\n{'='*80}")
    print(f"Starting scenario: {scenario.name}")
    print(f"Feature: {feature.name}")
    print(f"{'='*80}\n")


def pytest_bdd_after_scenario(request, feature, scenario):
    """Hook called after each BDD scenario"""
    print(f"\n{'='*80}")
    print(f"Completed scenario: {scenario.name}")
    print(f"{'='*80}\n")


def pytest_bdd_step_error(request, feature, scenario, step, step_func, step_func_args, exception):
    """Hook called when a BDD step fails"""
    print(f"\n{'!'*80}")
    print(f"STEP FAILED: {step.type} {step.name}")
    print(f"Error: {exception}")
    print(f"{'!'*80}\n")
