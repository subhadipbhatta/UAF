# Creating a New Project

When the user specifies a custom project path (e.g., `src/projects/my_project`), create the complete project structure with all required files.

## Required Project Directory Structure

```
src/projects/<project_name>/
├── __init__.py
├── conftest.py                          # Root conftest for path setup
├── pytest.ini                           # Pytest configuration
├── configuration/
│   ├── common/
│   │   ├── config.ini                   # Project configuration
│   │   └── logger.ini                   # Logging configuration
│   └── environments/
│       └── qa.ini                       # Environment-specific settings
├── features/                            # Gherkin feature files
│   └── <feature_name>.feature
├── pagejsons_playwright/                # Page element JSON definitions
│   └── <page_name>_page.json
├── pageobjects/
│   ├── __init__.py
│   └── pw_pages/                        # Generated page objects
│       ├── __init__.py
│       └── <PageName>.py
├── reports/
│   ├── .gitkeep
│   └── logs/
│       └── utility/                     # Required for POM generator logs
└── tests/
    ├── __init__.py
    ├── conftest.py                      # Test fixtures and hooks
    └── step_defs/
        ├── __init__.py
        └── test_<feature>_steps.py
```

## Required Configuration Files

### 1. Root conftest.py (`<PROJECT_PATH>/conftest.py`)

```python
"""
Root-level pytest configuration for Playwright BDD.
This file is loaded BEFORE tests/conftest.py and before test collection.
"""
import os
import sys

# Add framework src to path if not already there
framework_src = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
if framework_src not in sys.path:
    sys.path.insert(0, framework_src)
```

### 2. pytest.ini (`<PROJECT_PATH>/pytest.ini`)

```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short
filterwarnings =
    ignore::DeprecationWarning
    ignore::pytest.PytestUnknownMarkWarning
markers =
    ui: marks tests as UI tests (deselect with '-m "not ui"')
    bdd: marks tests as BDD tests
```

### 3. config.ini (`<PROJECT_PATH>/configuration/common/config.ini`)

```ini
[common]
project.name=<Project Name>
project.version=1.0.0
framework.version=1.0.0
```

### 4. logger.ini (`<PROJECT_PATH>/configuration/common/logger.ini`)

```ini
[loggers]
keys=root,test,api,ui,bdd

[handlers]
keys=consoleHandler,fileHandler

[formatters]
keys=detailed,simple

[logger_root]
level=INFO
handlers=consoleHandler,fileHandler

[logger_test]
level=DEBUG
handlers=consoleHandler,fileHandler
qualname=TEST
propagate=0

[logger_api]
level=DEBUG
handlers=consoleHandler,fileHandler
qualname=API
propagate=0

[logger_ui]
level=DEBUG
handlers=consoleHandler,fileHandler
qualname=UI
propagate=0

[logger_bdd]
level=DEBUG
handlers=consoleHandler,fileHandler
qualname=BDD_TEST
propagate=0

[handler_consoleHandler]
class=StreamHandler
level=INFO
formatter=simple
args=(sys.stdout,)

[handler_fileHandler]
class=FileHandler
level=DEBUG
formatter=detailed
args=('reports/test.log', 'a')

[formatter_detailed]
format=%(asctime)s - [%(levelname)s] - %(name)s - %(filename)s:%(lineno)d - %(message)s
datefmt=%Y-%m-%d %H:%M:%S

[formatter_simple]
format=[%(levelname)s] %(name)s: %(message)s
```

### 5. qa.ini (`<PROJECT_PATH>/configuration/environments/qa.ini`)

Replace `<BASE_URL>` with the user's target application URL.

```ini
[urls]
test.baseURI1.homepage=<BASE_URL>

[credentials]
test.username=<username>
test.password=<password>

[browser]
browser=chromium
headless=false
viewport_width=1920
viewport_height=1080
slow_mo=500
timeout=30000
```

### 6. Tests conftest.py (`<PROJECT_PATH>/tests/conftest.py`)

```python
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
```

### 7. Required __init__.py Files

Create empty `__init__.py` files in:
- `<PROJECT_PATH>/__init__.py`
- `<PROJECT_PATH>/pageobjects/__init__.py`
- `<PROJECT_PATH>/pageobjects/pw_pages/__init__.py`
- `<PROJECT_PATH>/tests/__init__.py`
- `<PROJECT_PATH>/tests/step_defs/__init__.py`

### 8. Create Logs Directory

The POM generator requires this directory to exist:
```
<PROJECT_PATH>/reports/logs/utility/
```
