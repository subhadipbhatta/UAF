# HCSC Automation Framework Documentation

## Overview

The **HCSC Automation Framework** is a comprehensive test automation solution built on Python, Playwright, and pytest-bdd. It provides a unified architecture for both **UI (Browser)** and **API** testing using the Page Object Model (POM) pattern and Behavior-Driven Development (BDD) approach.

---

## Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [Directory Structure](#directory-structure)
3. [Core Components](#core-components)
4. [UI Testing Components](#ui-testing-components)
5. [API Testing Components](#api-testing-components)
6. [Project Structure](#project-structure)
7. [Configuration Management](#configuration-management)
8. [Workflow & Execution](#workflow--execution)
9. [Creating New Tests](#creating-new-tests)
10. [Best Practices](#best-practices)
11. [Commands Reference](#commands-reference)

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           Test Layer (BDD Features)                         │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐             │
│  │  Feature Files  │  │ Step Definitions│  │    Fixtures     │             │
│  │   (.feature)    │  │   (test_*.py)   │  │  (conftest.py)  │             │
│  └────────┬────────┘  └────────┬────────┘  └────────┬────────┘             │
└───────────┼─────────────────────┼─────────────────────┼─────────────────────┘
            │                     │                     │
            ▼                     ▼                     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         Page/API Objects Layer                              │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐             │
│  │  Page Objects   │  │ Page Verifica-  │  │   API Objects   │             │
│  │  (pw_actions/)  │  │ tions (pw_veri- │  │ (api_objects/)  │             │
│  │                 │  │ fications/)     │  │                 │             │
│  └────────┬────────┘  └────────┬────────┘  └────────┬────────┘             │
└───────────┼─────────────────────┼─────────────────────┼─────────────────────┘
            │                     │                     │
            ▼                     ▼                     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         Framework Core (collab/)                            │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐             │
│  │ BasePagePlay-   │  │ PlaywrightAPI   │  │ PlaywrightMana- │             │
│  │ wright          │  │ Wrapper         │  │ ger (Singleton) │             │
│  └────────┬────────┘  └────────┬────────┘  └────────┬────────┘             │
└───────────┼─────────────────────┼─────────────────────┼─────────────────────┘
            │                     │                     │
            ▼                     ▼                     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         Playwright Engine                                   │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                    Unified Playwright Instance                       │   │
│  │         (Browser + API Context from single sync_playwright)          │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Directory Structure

```
hcsc_simplified/
├── src/
│   ├── collab/                          # Core Framework Library
│   │   ├── core/                        # Core utilities
│   │   │   ├── common/                  # Common decorators
│   │   │   ├── constants/               # Framework constants
│   │   │   ├── settings/                # Base settings
│   │   │   └── utils/                   # Utilities
│   │   │       ├── config_reader.py     # Configuration loader
│   │   │       ├── logger_factory.py    # Logger configuration
│   │   │       └── datetime_handler.py  # Date/time utilities
│   │   │
│   │   ├── ui/                          # UI Testing Components
│   │   │   ├── base/                    # Base classes
│   │   │   │   ├── base_page_playwright.py         # Base page class
│   │   │   │   ├── base_actions_playwright.py      # Action methods
│   │   │   │   ├── base_verifications_playwright.py # Verification methods
│   │   │   │   └── base_locator_playwright.py      # Locator utilities
│   │   │   ├── utils/
│   │   │   │   └── playwright_manager.py           # Unified Playwright manager
│   │   │   ├── constants/               # UI constants
│   │   │   └── exceptions/              # UI exceptions
│   │   │
│   │   └── restapi/                     # API Testing Components
│   │       ├── base/
│   │       │   └── base_path_playwright.py         # Base API path class
│   │       ├── request/
│   │       │   ├── playwright_wrapper.py           # API wrapper
│   │       │   ├── playwright_kwargs.py            # Request parameters
│   │       │   └── playwright_auth.py              # Authentication
│   │       ├── response/
│   │       │   ├── playwright_response_validator.py # Response validation
│   │       │   └── playwright_response_history.py   # Response history
│   │       └── exceptions/              # API exceptions
│   │
│   └── projects/                        # Test Projects
│       └── project_playwright_bdd/      # BDD Test Project
│           ├── features/                # Gherkin feature files
│           ├── tests/
│           │   ├── conftest.py          # Pytest fixtures
│           │   └── step_defs/           # Step definitions
│           ├── pageobjects/
│           │   ├── pw_actions/          # Page action classes
│           │   └── pw_verifications/    # Page verification classes
│           ├── api_objects/             # API object classes
│           ├── pagejsons_playwright/    # Locator JSON definitions
│           ├── configuration/           # Environment configs
│           └── reports/                 # Test reports
│
├── requirements_core.txt                # Core dependencies
└── FRAMEWORK_DOCUMENTATION.md           # This file
```

---

## Core Components

### 1. LoggerFactory (`collab/core/utils/logger_factory.py`)

Provides centralized logging configuration using Python's `logging` module.

```python
from collab.core.utils.logger_factory import LoggerFactory

logger = LoggerFactory.get_logger("MY_LOGGER")
logger.info("This is an info message")
logger.error("This is an error message")
```

**Configuration:** `configuration/logger.ini`

### 2. ConfigReader (`collab/core/utils/config_reader.py`)

Loads and manages configuration from INI files.

```python
from collab.core.utils.config_reader import ConfigReader

ConfigReader.load_all_configs()
base_url = ConfigReader.environment.get("urls", "test.baseURI1.homepage")
```

**Configuration Files:**
- `configuration/common.ini` - Common settings
- `configuration/environments/qa.ini` - Environment-specific settings

### 3. PlaywrightManager (`collab/ui/utils/playwright_manager.py`)

**Singleton** class that manages a single Playwright instance for both UI and API testing. This prevents asyncio loop conflicts.

```python
from collab.ui.utils.playwright_manager import PlaywrightManager

manager = PlaywrightManager.get_instance()
manager.start()

# For UI
page = manager.create_browser_page()

# For API
api_context = manager.create_api_context()

# Cleanup
manager.dispose()
```

---

## UI Testing Components

### 1. BasePagePlaywright (`collab/ui/base/base_page_playwright.py`)

Base class for all Page Objects. Provides:
- `self.page` - Playwright Page object
- `self.do` - Action methods (click, input_text, etc.)
- `self.verify` - Verification methods (is_present, is_text, etc.)
- `self.locate` - Locator utilities

### 2. BaseActionsPlaywright (`collab/ui/base/base_actions_playwright.py`)

Provides UI action methods:

| Method | Description |
|--------|-------------|
| `input_text(locator, text)` | Enter text into field |
| `click(locator)` | Click element |
| `double_click(locator)` | Double-click element |
| `get_text(locator)` | Get element text |
| `get_value(locator)` | Get input value |
| `clear_value(locator)` | Clear input field |
| `get_attribute(locator, attr)` | Get element attribute |
| `select_option(locator)` | Select checkbox/radio |
| `drop_down_select_item_by_value(locator, value)` | Select dropdown by value |
| `drop_down_select_item_by_text(locator, text)` | Select dropdown by text |

### 3. BaseVerificationsPlaywright (`collab/ui/base/base_verifications_playwright.py`)

Provides UI verification methods:

| Method | Description |
|--------|-------------|
| `is_present(locator)` | Check if element exists |
| `is_displayed(locator)` | Check if element is visible |
| `is_text(locator, expected)` | Verify element text |
| `is_value(locator, expected)` | Verify input value |
| `is_enabled(locator)` | Check if element is enabled |
| `is_attribute_value(locator, attr, value)` | Verify attribute value |

### 4. Locator Format

Locators use the format: `"locator_type|locator_value"`

```python
# Examples
tb_username = "id|username"
btn_submit = "css_selector|button.submit"
link_home = "xpath|//a[@href='/home']"
lb_title = "text|Welcome"
```

**Supported Locator Types:**
- `id` - Element ID
- `name` - Element name attribute
- `css_selector` - CSS selector
- `xpath` - XPath expression
- `text` - Text content
- `placeholder` - Placeholder attribute
- `role` - ARIA role

---

## API Testing Components

### 1. PlaywrightAPIWrapper (`collab/restapi/request/playwright_wrapper.py`)

Main API wrapper providing HTTP methods:

```python
from collab.restapi.request.playwright_wrapper import PlaywrightAPIWrapper

api = PlaywrightAPIWrapper(context_manager=context)

# HTTP Methods
response = api.get("/users")
response = api.post("/users", json={"name": "John"})
response = api.put("/users/1", json={"name": "Jane"})
response = api.delete("/users/1")
response = api.patch("/users/1", json={"status": "active"})
```

### 2. PlaywrightResponseValidator (`collab/restapi/response/playwright_response_validator.py`)

Response validation and extraction:

```python
response = api.get("/users")

# Get response data
status = response.response.status
json_data = response.get_json()
text = response.response.text()
headers = response.response.headers
```

### 3. API Object Pattern

Create dedicated API objects for each service:

```python
class HTTPBinAPI:
    def __init__(self, api_client):
        self.client = api_client
        self.base_url = "https://httpbin.org"
    
    def get_users(self):
        return self.client.get(f"{self.base_url}/get")
    
    def create_user(self, data):
        return self.client.post(f"{self.base_url}/post", json=data)
```

---

## Project Structure

### Feature Files (`features/`)

Gherkin syntax for BDD scenarios:

```gherkin
@smoke @api
Feature: HTTPBin API Testing

  Background:
    Given the HTTPBin API is initialized

  @api
  Scenario: Verify GET request via API
    When I send a GET request via HTTPBin API
    Then the API response status should be 200
```

### Step Definitions (`tests/step_defs/`)

Python implementations for Gherkin steps:

```python
from pytest_bdd import scenarios, given, when, then, parsers

scenarios('../features/httpbin_integration.feature')

@given('the HTTPBin API is initialized')
def initialize_api(httpbin_api, logger):
    logger.info("HTTPBin initialized")
    return True

@when('I send a GET request via HTTPBin API')
def send_get_request(httpbin_api, test_data, logger):
    response = httpbin_api.get()
    test_data['api_status'] = response.response.status

@then(parsers.parse('the API response status should be {status:d}'))
def verify_status(test_data, status):
    assert test_data['api_status'] == status
```

### Page Objects (`pageobjects/pw_actions/`)

UI action classes extending BasePagePlaywright:

```python
from collab.ui.base.base_page_playwright import BasePagePlaywright

class LoginPage(BasePagePlaywright):
    # Locators
    tb_username = "id|username"
    tb_password = "id|password"
    btn_login = "css_selector|button.login"
    
    def __init__(self, page):
        super().__init__(page)
    
    def input_username(self, username):
        self.do.input_text(self.tb_username, username)
        return self
    
    def input_password(self, password):
        self.do.input_text(self.tb_password, password)
        return self
    
    def click_login(self):
        self.do.click(self.btn_login)
        return self
    
    def login(self, username, password):
        """Fluent method for complete login."""
        return self.input_username(username)\
                   .input_password(password)\
                   .click_login()
```

### Page Verifications (`pageobjects/pw_verifications/`)

Verification classes extending action classes:

```python
from projects.project_playwright_bdd.pageobjects.pw_actions.LoginPage import LoginPage

class LoginPageVerification(LoginPage):
    def __init__(self, page):
        super().__init__(page)
    
    def is_present_username_field(self):
        return self.verify.is_present(self.tb_username)
    
    def is_present_login_button(self):
        return self.verify.is_present(self.btn_login)
    
    def verify_login_page_loaded(self):
        return self.is_present_username_field() and \
               self.is_present_login_button()
```

### Page JSON Definitions (`pagejsons_playwright/`)

JSON-based locator definitions for code generation:

```json
[
  {
    "pageName": "LoginPage",
    "locators": [
      {
        "elementName": "username_field",
        "elementType": "TextBox",
        "locatorIdentifierType": "id",
        "locatorIdentifierValue": "username"
      }
    ]
  }
]
```

### Fixtures (`tests/conftest.py`)

Pytest fixtures for test setup:

```python
import pytest
from collab.ui.utils.playwright_manager import PlaywrightManager

@pytest.fixture(scope='session')
def playwright_manager():
    manager = PlaywrightManager.get_instance()
    manager.start()
    yield manager
    manager.dispose()

@pytest.fixture(scope='function')
def page(playwright_browser_context):
    page = playwright_browser_context.new_page()
    yield page
    page.close()

@pytest.fixture
def login_page(page):
    return LoginPage(page)
```

---

## Configuration Management

### Environment Configuration (`configuration/environments/qa.ini`)

```ini
[urls]
test.baseURI1.homepage=https://the-internet.herokuapp.com
test.httpbin.api=https://httpbin.org

[credentials]
test.username=testuser
test.password=password123

[browser]
browser=chromium
headless=false
slow_mo=500
timeout=30000

[api]
timeout=30000
retry_count=3
```

### Logger Configuration (`configuration/logger.ini`)

```ini
[loggers]
keys=root,BDD_TEST

[handlers]
keys=consoleHandler,fileHandler

[formatters]
keys=standardFormatter

[logger_BDD_TEST]
level=DEBUG
handlers=consoleHandler,fileHandler
qualname=BDD_TEST

[handler_consoleHandler]
class=StreamHandler
level=INFO
formatter=standardFormatter
args=(sys.stdout,)

[formatter_standardFormatter]
format=[%(levelname)s] %(name)s: %(message)s
```

---

## Workflow & Execution

### Test Execution Flow

```
1. pytest discovers tests
         │
         ▼
2. conftest.py fixtures initialize
   ├── PlaywrightManager.start()
   ├── ConfigReader.load_all_configs()
   └── LoggerFactory.get_logger()
         │
         ▼
3. Feature file scenarios parsed
         │
         ▼
4. Step definitions executed
   ├── Page Objects perform UI actions
   └── API Objects perform API calls
         │
         ▼
5. Assertions validate results
         │
         ▼
6. Fixtures cleanup
   └── PlaywrightManager.dispose()
```

### Running Tests

```bash
# Set PYTHONPATH (required)
$env:PYTHONPATH = "c:\path\to\hcsc_simplified\src"

# Navigate to project
cd src/projects/project_playwright_bdd

# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/step_defs/test_httpbin_framework_steps.py -v

# Run by marker
pytest tests/ -m "smoke" -v
pytest tests/ -m "api" -v
pytest tests/ -m "ui" -v
pytest tests/ -m "httpbin" -v

# Run with HTML report
pytest tests/ -v --html=reports/report.html

# Run excluding skipped tests
pytest tests/ -v -m "not skip"
```

---

## Creating New Tests

### Step 1: Create Feature File

```gherkin
# features/my_feature.feature
@myfeature @smoke
Feature: My New Feature

  Background:
    Given the application is initialized

  Scenario: Test scenario description
    When I perform some action
    Then I should see expected result
```

### Step 2: Create Page Object (for UI tests)

```python
# pageobjects/pw_actions/MyPage.py
from collab.ui.base.base_page_playwright import BasePagePlaywright

class MyPage(BasePagePlaywright):
    btn_action = "css_selector|button.action"
    lb_result = "id|result"
    
    def __init__(self, page):
        super().__init__(page)
    
    def click_action_button(self):
        self.do.click(self.btn_action)
        return self
    
    def get_result_text(self):
        return self.do.get_text(self.lb_result)
```

### Step 3: Create API Object (for API tests)

```python
# api_objects/my_api.py
class MyAPI:
    def __init__(self, api_client, base_url="https://api.example.com"):
        self.client = api_client
        self.base_url = base_url
    
    def get_resource(self, resource_id):
        return self.client.get(f"{self.base_url}/resources/{resource_id}")
    
    def create_resource(self, data):
        return self.client.post(f"{self.base_url}/resources", json=data)
```

### Step 4: Create Step Definitions

```python
# tests/step_defs/test_my_steps.py
import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from projects.project_playwright_bdd.pageobjects.pw_actions.MyPage import MyPage
from projects.project_playwright_bdd.api_objects.my_api import MyAPI

scenarios('../features/my_feature.feature')

@pytest.fixture
def my_page(page):
    return MyPage(page)

@pytest.fixture
def my_api(playwright_api_client):
    return MyAPI(playwright_api_client)

@given('the application is initialized')
def app_initialized(my_api, logger):
    logger.info("Application initialized")

@when('I perform some action')
def perform_action(my_page, test_data):
    my_page.click_action_button()
    test_data['result'] = my_page.get_result_text()

@then('I should see expected result')
def verify_result(test_data):
    assert test_data['result'] == "Expected"
```

### Step 5: Add Marker to pytest.ini

```ini
markers =
    myfeature: My feature tests
```

---

## Best Practices

### 1. Page Object Design
- One Page Object per page/component
- Keep locators as class attributes
- Use fluent methods (return `self`) for chaining
- Separate actions from verifications

### 2. API Object Design
- One API Object per service/endpoint group
- Store last response for verification
- Provide helper methods for common operations

### 3. Step Definitions
- Keep steps small and focused
- Use fixtures for page/API object injection
- Store shared data in `test_data` fixture
- Use `parsers.parse()` for parameterized steps

### 4. Locator Strategy
- Prefer `id` > `css_selector` > `xpath`
- Avoid brittle locators (indexes, absolute paths)
- Use descriptive locator variable names with prefixes:
  - `tb_` - TextBox
  - `btn_` - Button
  - `lb_` - Label
  - `link_` - Link
  - `cb_` - CheckBox
  - `rb_` - RadioButton
  - `dd_` - Dropdown

### 5. Configuration
- Environment-specific values in `qa.ini`
- Shared values in `common.ini`
- Never hardcode URLs or credentials

---

## Commands Reference

```bash
# Environment Setup
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements_core.txt
playwright install

# Set PYTHONPATH
$env:PYTHONPATH = "path\to\hcsc_simplified\src"

# Run Tests
pytest tests/ -v                                    # All tests
pytest tests/ -v -m "smoke"                         # Smoke tests only
pytest tests/ -v -m "api"                           # API tests only
pytest tests/ -v -m "ui"                            # UI tests only
pytest tests/ -v -m "httpbin"                       # HTTPBin tests
pytest tests/ -v -m "not skip"                      # Exclude skipped
pytest tests/ -v --tb=short                         # Short traceback
pytest tests/ -v --html=reports/report.html         # HTML report
pytest tests/ -v -k "test_name"                     # Specific test

# Debug Mode
pytest tests/ -v -s                                 # Show print statements
pytest tests/ -v --pdb                              # Drop to debugger on failure
```

---

## Technology Stack

| Component | Technology | Version |
|-----------|------------|---------|
| Language | Python | 3.11+ |
| Browser Automation | Playwright | 1.40+ |
| Test Framework | pytest | 7.3+ |
| BDD Framework | pytest-bdd | 6.1+ |
| Reporting | pytest-html | 3.2+ |
| Parallel Execution | pytest-xdist | 3.3+ |

---

## Support

For framework issues or enhancements, please refer to:
- Framework source: `src/collab/`
- Example project: `src/projects/project_playwright_bdd/`
- This documentation: `FRAMEWORK_DOCUMENTATION.md`
