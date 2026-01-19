# Project Playwright BDD - Complete Documentation

## Overview

**Project Playwright BDD** is a Behavior-Driven Development (BDD) test automation project built on the HCSC Automation Framework. It combines Playwright for browser automation, pytest-bdd for Gherkin-style test specifications, and a robust Page Object Model architecture for maintainable, scalable tests.

---

## Table of Contents

1. [Project Structure](#project-structure)
2. [Configuration Files](#configuration-files)
3. [Feature Files](#feature-files)
4. [Page Objects](#page-objects)
5. [API Objects](#api-objects)
6. [Step Definitions](#step-definitions)
7. [Fixtures](#fixtures)
8. [Locator JSON Definitions](#locator-json-definitions)
9. [Test Markers](#test-markers)
10. [Test Execution](#test-execution)
11. [Reports](#reports)
12. [Component Workflow](#component-workflow)
13. [Adding New Tests](#adding-new-tests)
14. [Best Practices](#best-practices)

---

## Project Structure

```
project_playwright_bdd/
├── conftest.py                      # Root-level pytest config (PYTHONPATH setup)
├── pytest.ini                       # Pytest configuration & markers
├── requirements.txt                 # Project-specific dependencies
├── run_tests.bat                    # Windows test runner script
├── run_tests.sh                     # Linux/Mac test runner script
│
├── configuration/                   # Environment & Logger configuration
│   ├── common/
│   │   ├── config.ini              # Common configuration settings
│   │   └── logger.ini              # Logging configuration
│   └── environments/
│       └── qa.ini                  # QA environment settings
│
├── features/                        # Gherkin Feature Files
│   ├── httpbin_integration.feature # HTTPBin UI + API tests
│   ├── login.feature               # Login page tests
│   ├── api_user_management.feature # API-only tests
│   └── ui_api_integration.feature  # Combined UI/API tests
│
├── pagejsons_playwright/            # Locator JSON Definitions
│   ├── httpbin_page.json           # HTTPBin page locators
│   ├── login_page.json             # Login page locators
│   └── dashboard_page.json         # Dashboard page locators
│
├── pageobjects/                     # Page Object Classes
│   ├── pw_actions/                 # Action methods (click, input, etc.)
│   │   ├── HTTPBinFormsPage.py
│   │   ├── LoginPage.py
│   │   └── DashboardPage.py
│   └── pw_verifications/           # Verification methods (assertions)
│       ├── HTTPBinFormsPageVerification.py
│       ├── LoginPageVerification.py
│       └── DashboardPageVerification.py
│
├── api_objects/                     # API Object Classes
│   └── httpbin_api.py              # HTTPBin API endpoints
│
├── tests/                           # Test Directory
│   ├── conftest.py                 # Fixtures (browser, API, config, logger)
│   └── step_defs/                  # BDD Step Definitions
│       ├── test_httpbin_framework_steps.py
│       ├── test_login_steps.py
│       ├── test_api_steps.py
│       └── test_integration_steps.py
│
└── reports/                         # Test Reports Output
    └── .gitkeep
```

---

## Configuration Files

### 1. pytest.ini

Pytest configuration controlling test discovery, markers, and BDD settings.

```ini
[pytest]
minversion = 6.0
python_files = test_*.py
python_functions = test_*
testpaths = tests

addopts =
    -v
    --strict-markers
    --tb=short

# BDD feature file location
bdd_features_base_dir = features/

# Available test markers
markers =
    smoke: Smoke tests
    regression: Regression tests
    api: API tests
    ui: UI tests
    integration: Integration tests
    httpbin: HTTPBin.org tests
```

**Key Settings:**

| Setting | Description |
|---------|-------------|
| `testpaths` | Directory containing tests |
| `bdd_features_base_dir` | Location of .feature files |
| `addopts` | Default command-line options |
| `markers` | Custom test markers for filtering |

### 2. configuration/environments/qa.ini

Environment-specific configuration values.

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

**Sections:**

| Section | Purpose |
|---------|---------|
| `[urls]` | Base URLs for different environments/services |
| `[credentials]` | Test account credentials |
| `[browser]` | Browser launch settings |
| `[api]` | API request settings |

### 3. configuration/common/logger.ini

Python logging configuration.

```ini
[loggers]
keys=root,test,api,ui,bdd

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
```

**Available Loggers:**

| Logger Name | Purpose |
|-------------|---------|
| `BDD_TEST` | Main test logger |
| `API` | API-specific logging |
| `UI` | UI-specific logging |
| `TEST` | General test logging |

---

## Feature Files

Feature files define test scenarios in Gherkin syntax. Located in `features/` directory.

### Structure

```gherkin
@httpbin @integration @ui @api
Feature: Feature Description
  Additional context about the feature

  Background:
    Given common setup steps

  @smoke @ui
  Scenario: Scenario Description
    Given some precondition
    When an action is performed
    Then expected outcome occurs
```

### Current Feature Files

| File | Description | Markers |
|------|-------------|---------|
| `httpbin_integration.feature` | HTTPBin UI + API tests | `@httpbin`, `@integration` |
| `login.feature` | Login functionality tests | `@ui`, `@smoke` |
| `api_user_management.feature` | API-only user management | `@api` |
| `ui_api_integration.feature` | Combined UI/API flows | `@integration` |

### Example Feature

```gherkin
# features/httpbin_integration.feature

@httpbin @integration @ui @api
Feature: HTTPBin UI and API Integration Testing
  Demonstrates combined UI and API testing using httpbin.org

  Background:
    Given the HTTPBin application is initialized

  @smoke @ui
  Scenario: Submit pizza order form via UI
    Given I am on the HTTPBin forms page
    When I fill the pizza order form:
      | field    | value          |
      | customer | John Doe       |
      | size     | medium         |
      | toppings | bacon, cheese  |
    And I submit the order
    Then I should see the form submission response

  @api @smoke
  Scenario: Verify GET request via API
    When I send a GET request via HTTPBin API
    Then the API response status should be 200
```

---

## Page Objects

Page Objects encapsulate UI elements and actions for each page. Split into **Actions** and **Verifications**.

### Directory Structure

```
pageobjects/
├── pw_actions/           # Action methods
│   └── HTTPBinFormsPage.py
└── pw_verifications/     # Verification methods
    └── HTTPBinFormsPageVerification.py
```

### Action Page Object

```python
# pageobjects/pw_actions/HTTPBinFormsPage.py

from collab.ui.base.base_page_playwright import BasePagePlaywright

class HTTPBinFormsPage(BasePagePlaywright):
    """Page Object for HTTPBin Pizza Order Form."""
    
    # === LOCATORS (format: "type|value") ===
    tb_customer_name = "name|custname"
    tb_email = "name|custemail"
    rb_size_medium = "css_selector|input[name='size'][value='medium']"
    cb_topping_bacon = "css_selector|input[name='topping'][value='bacon']"
    btn_submit_order = "css_selector|button:has-text('Submit order')"
    
    def __init__(self, page):
        super(HTTPBinFormsPage, self).__init__(page)
    
    # === ACTION METHODS ===
    def input_customer_name(self, text):
        """Enter customer name."""
        self.do.input_text(self.tb_customer_name, text)
        return self  # Fluent pattern
    
    def select_size_medium(self):
        """Select medium pizza size."""
        self.do.click(self.rb_size_medium)
        return self
    
    def check_topping_bacon(self):
        """Check bacon topping."""
        self.do.click(self.cb_topping_bacon)
        return self
    
    def submit_order(self):
        """Submit the order form."""
        self.do.click(self.btn_submit_order)
        return self
    
    # === COMPOSITE ACTIONS ===
    def place_order(self, customer, size, toppings):
        """Complete order flow."""
        return self.input_customer_name(customer)\
                   .select_size(size)\
                   .check_toppings(toppings)\
                   .submit_order()
```

### Verification Page Object

```python
# pageobjects/pw_verifications/HTTPBinFormsPageVerification.py

from projects.project_playwright_bdd.pageobjects.pw_actions.HTTPBinFormsPage import HTTPBinFormsPage

class HTTPBinFormsPageVerification(HTTPBinFormsPage):
    """Verification methods for HTTPBin Forms Page."""
    
    def __init__(self, page):
        super(HTTPBinFormsPageVerification, self).__init__(page)
    
    # === VERIFICATION METHODS ===
    def is_present_customer_name_field(self):
        """Verify customer name field exists."""
        return self.verify.is_present(self.tb_customer_name)
    
    def is_value_customer_name(self, expected_value):
        """Verify customer name field value."""
        return self.verify.is_value(self.tb_customer_name, expected_value)
    
    def is_present_submit_button(self):
        """Verify submit button exists."""
        return self.verify.is_present(self.btn_submit_order)
    
    def verify_form_loaded(self):
        """Verify form page is fully loaded."""
        return self.is_present_customer_name_field() and \
               self.is_present_submit_button()
```

### Locator Format

Locators use the format: `"locator_type|locator_value"`

| Type | Description | Example |
|------|-------------|---------|
| `id` | Element ID | `"id|username"` |
| `name` | Element name attribute | `"name|custname"` |
| `css_selector` | CSS selector | `"css_selector|button.submit"` |
| `xpath` | XPath expression | `"xpath|//div[@class='form']"` |
| `text` | Text content | `"text|Submit"` |
| `placeholder` | Placeholder text | `"placeholder|Enter name"` |
| `role` | ARIA role | `"role|button"` |

### Naming Conventions

| Prefix | Element Type |
|--------|--------------|
| `tb_` | TextBox (input field) |
| `btn_` | Button |
| `lb_` | Label |
| `link_` | Link/Anchor |
| `cb_` | CheckBox |
| `rb_` | RadioButton |
| `dd_` | Dropdown |
| `ta_` | TextArea |

---

## API Objects

API Objects encapsulate REST API endpoints and operations.

### Structure

```python
# api_objects/httpbin_api.py

from typing import Dict, Any
from collab.core.utils.logger_factory import LoggerFactory

logger = LoggerFactory.get_logger("HTTPBIN_API")

class HTTPBinAPI:
    """API Object for HTTPBin endpoints."""
    
    BASE_URL = "https://httpbin.org"
    
    def __init__(self, api_client, base_url: str = None):
        """
        Initialize HTTPBin API object.
        
        Args:
            api_client: Playwright API client (PlaywrightAPIWrapper)
            base_url: Optional base URL override
        """
        self.client = api_client
        self.base_url = base_url or self.BASE_URL
        self.logger = logger
        self.last_response = None
        self.last_status = None
    
    def _build_url(self, endpoint: str) -> str:
        """Build full URL from endpoint."""
        return f"{self.base_url}{endpoint}"
    
    def _handle_response(self, response):
        """Store response for later verification."""
        self.last_response = response
        self.last_status = response.response.status
        return response
    
    # === HTTP METHODS ===
    
    def get(self, params: Dict[str, str] = None):
        """GET request to /get endpoint."""
        url = self._build_url("/get")
        if params:
            query_string = "&".join(f"{k}={v}" for k, v in params.items())
            url = f"{url}?{query_string}"
        
        self.logger.info(f"GET request to: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    def post(self, data: Dict = None, json_data: Dict = None):
        """POST request to /post endpoint."""
        url = self._build_url("/post")
        self.logger.info(f"POST request to: {url}")
        
        if json_data:
            response = self.client.post(url, json=json_data)
        else:
            response = self.client.post(url, data=data)
        
        return self._handle_response(response)
    
    def put(self, json_data: Dict = None):
        """PUT request to /put endpoint."""
        url = self._build_url("/put")
        self.logger.info(f"PUT request to: {url}")
        response = self.client.put(url, json=json_data)
        return self._handle_response(response)
    
    def delete(self):
        """DELETE request to /delete endpoint."""
        url = self._build_url("/delete")
        self.logger.info(f"DELETE request to: {url}")
        response = self.client.delete(url)
        return self._handle_response(response)
    
    # === HELPER METHODS ===
    
    def get_last_status(self) -> int:
        """Get last response status code."""
        return self.last_status
    
    def get_last_json(self) -> Dict:
        """Get last response as JSON."""
        if self.last_response:
            return self.last_response.get_json()
        return {}
```

### API Object Pattern

1. **Constructor** - Accept API client and optional base URL
2. **URL Builder** - Helper to construct full URLs
3. **Response Handler** - Store response for later verification
4. **HTTP Methods** - One method per endpoint
5. **Helper Methods** - `get_last_status()`, `get_last_json()`

---

## Step Definitions

Step definitions connect Gherkin steps to Python code.

### File Structure

```python
# tests/step_defs/test_httpbin_framework_steps.py

import pytest
from pytest_bdd import scenarios, given, when, then, parsers

from collab.core.utils.logger_factory import LoggerFactory
from projects.project_playwright_bdd.pageobjects.pw_actions.HTTPBinFormsPage import HTTPBinFormsPage
from projects.project_playwright_bdd.api_objects.httpbin_api import HTTPBinAPI

# Load scenarios from feature file
scenarios('../features/httpbin_integration.feature')

logger = LoggerFactory.get_logger("BDD_HTTPBIN")

# ===== FIXTURES =====

@pytest.fixture
def httpbin_forms_page(page):
    """HTTPBin Forms Page Object."""
    return HTTPBinFormsPage(page)

@pytest.fixture
def httpbin_api(playwright_api_client):
    """HTTPBin API Object."""
    return HTTPBinAPI(playwright_api_client)

# ===== GIVEN STEPS =====

@given('the HTTPBin application is initialized')
def httpbin_initialized(httpbin_api, logger):
    """Initialize HTTPBin application."""
    logger.info("HTTPBin initialized")
    return True

@given('I am on the HTTPBin forms page')
def on_forms_page(page, httpbin_forms_page, logger):
    """Navigate to HTTPBin forms page."""
    page.goto("https://httpbin.org/forms/post")
    page.wait_for_load_state("networkidle")

# ===== WHEN STEPS =====

@when('I send a GET request via HTTPBin API')
def send_get_request(httpbin_api, test_data, logger):
    """Send GET request via API."""
    logger.info("Sending GET request")
    response = httpbin_api.get()
    test_data['api_response'] = response
    test_data['api_status'] = httpbin_api.get_last_status()

@when(parsers.parse('I fill the pizza order form:\n{table}'))
def fill_pizza_form(httpbin_forms_page, table, test_data, logger):
    """Fill pizza order form from table data."""
    # Parse table format
    lines = [l.strip() for l in table.split('\n') if '|' in l]
    form_data = {}
    for line in lines:
        parts = [p.strip() for p in line.split('|') if p.strip()]
        if len(parts) == 2 and parts[0] not in ['field', 'Field']:
            form_data[parts[0]] = parts[1]
    
    # Fill form
    if 'customer' in form_data:
        httpbin_forms_page.input_customer_name(form_data['customer'])
    if 'size' in form_data:
        httpbin_forms_page.select_size(form_data['size'])

# ===== THEN STEPS =====

@then(parsers.parse('the API response status should be {status:d}'))
def verify_api_status(test_data, status, logger):
    """Verify API response status."""
    actual_status = test_data.get('api_status')
    logger.info(f"Expected: {status}, Actual: {actual_status}")
    assert actual_status == status

@then('I should see the form submission response')
def verify_form_response(page, logger):
    """Verify form was submitted."""
    assert 'httpbin.org' in page.url
    logger.info("Form submitted successfully")
```

### Step Definition Patterns

| Pattern | Example |
|---------|---------|
| Simple text | `@given('I am logged in')` |
| With parameter | `@then(parsers.parse('status should be {code:d}'))` |
| With table data | `@when(parsers.parse('I fill form:\n{table}'))` |

### Parser Types

| Parser | Description | Example |
|--------|-------------|---------|
| `{name}` | String parameter | `'user {name}'` → `name="John"` |
| `{count:d}` | Integer parameter | `'{count:d} items'` → `count=5` |
| `{price:f}` | Float parameter | `'${price:f}'` → `price=9.99` |

---

## Fixtures

Fixtures provide reusable test setup/teardown. Defined in `tests/conftest.py`.

### Available Fixtures

| Fixture | Scope | Purpose |
|---------|-------|---------|
| `playwright_manager` | Session | Unified Playwright instance (UI + API) |
| `logger` | Session | Framework logger |
| `prop` | Session | Configuration properties (ConfigReader) |
| `playwright_browser_context` | Function | Browser, context, page bundle |
| `page` | Function | Playwright Page object |
| `browser` | Function | Playwright Browser object |
| `context` | Function | Browser context |
| `playwright_api_context` | Session | API context for HTTP requests |
| `playwright_api_client` | Function | API wrapper for HTTP methods |
| `test_data` | Function | Dictionary for sharing data between steps |
| `base_page` | Function | BasePagePlaywright instance |

### Fixture Hierarchy

```
playwright_manager (session)
    │
    ├── playwright_browser_context (function)
    │   ├── page
    │   ├── browser
    │   └── context
    │
    └── playwright_api_context (session)
        └── playwright_api_client (function)
```

### Key Fixtures Explained

#### playwright_manager

```python
@pytest.fixture(scope='session')
def playwright_manager():
    """Unified Playwright instance for UI + API."""
    manager = PlaywrightManager.get_instance()
    manager.start()
    yield manager
    manager.dispose()
    PlaywrightManager.reset_instance()
```

#### page

```python
@pytest.fixture
def page(playwright_browser_context, logger):
    """Playwright page for UI interactions."""
    return playwright_browser_context['page']
```

#### playwright_api_client

```python
@pytest.fixture
def playwright_api_client(playwright_api_context, logger):
    """API client for HTTP requests."""
    return PlaywrightAPIWrapper(context_manager=playwright_api_context)
```

#### test_data

```python
@pytest.fixture
def test_data(logger):
    """Dictionary to share data between BDD steps."""
    return {}
```

### Usage in Step Definitions

```python
@when('I perform action')
def perform_action(page, httpbin_api, test_data, logger):
    # 'page' - for UI actions
    page.goto("https://example.com")
    
    # 'httpbin_api' - custom fixture injecting API object
    response = httpbin_api.get()
    
    # 'test_data' - share data between steps
    test_data['response'] = response
    
    # 'logger' - logging
    logger.info("Action performed")
```

---

## Locator JSON Definitions

JSON files define page locators for code generation. Located in `pagejsons_playwright/`.

### Structure

```json
[
  {
    "pageName": "HTTPBinFormsPage",
    "operation": "create",
    "parentClassName": "NA",
    "childClassNames": "NA",
    "locators": [
      {
        "elementName": "customer_name_field",
        "elementType": "TextBox",
        "locatorIdentifierType": "name",
        "locatorIdentifierValue": "custname",
        "elementActionMethods": "setText,getValue,clearText,getAttribute",
        "elementVerificationMethods": "verifyIsElementPresent,verifyElementValue"
      },
      {
        "elementName": "size_medium_radio",
        "elementType": "RadioButton",
        "locatorIdentifierType": "css_selector",
        "locatorIdentifierValue": "input[name='size'][value='medium']",
        "elementActionMethods": "click,isChecked,getAttribute",
        "elementVerificationMethods": "verifyIsElementPresent,verifyIsChecked"
      }
    ]
  }
]
```

### Field Descriptions

| Field | Description |
|-------|-------------|
| `pageName` | Name of the Page Object class |
| `operation` | `create` or `update` |
| `locators` | Array of element definitions |
| `elementName` | Unique element identifier |
| `elementType` | TextBox, Button, CheckBox, RadioButton, etc. |
| `locatorIdentifierType` | id, name, css_selector, xpath, etc. |
| `locatorIdentifierValue` | Actual locator value |
| `elementActionMethods` | Available action methods |
| `elementVerificationMethods` | Available verification methods |

---

## Test Markers

Markers categorize tests for selective execution. Defined in `pytest.ini`.

### Available Markers

| Marker | Description | Command |
|--------|-------------|---------|
| `@smoke` | Smoke tests | `pytest -m "smoke"` |
| `@regression` | Regression tests | `pytest -m "regression"` |
| `@api` | API-only tests | `pytest -m "api"` |
| `@ui` | UI-only tests | `pytest -m "ui"` |
| `@integration` | UI + API tests | `pytest -m "integration"` |
| `@httpbin` | HTTPBin tests | `pytest -m "httpbin"` |
| `@slow` | Slow running tests | `pytest -m "not slow"` |
| `@skip` | Tests to skip | `pytest -m "not skip"` |

### Marker Expressions

```bash
# Run smoke AND api tests
pytest -m "smoke and api"

# Run ui OR api tests
pytest -m "ui or api"

# Run everything except slow tests
pytest -m "not slow"

# Run httpbin smoke tests
pytest -m "httpbin and smoke"
```

---

## Test Execution

### Prerequisites

```bash
# 1. Activate virtual environment
cd c:\Users\PawanKumarSingh\demo\hcsc_simplified
.venv\Scripts\activate

# 2. Set PYTHONPATH
$env:PYTHONPATH = "c:\Users\PawanKumarSingh\demo\hcsc_simplified\src"

# 3. Navigate to project
cd src\projects\project_playwright_bdd
```

### Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run specific step definition file
pytest tests/step_defs/test_httpbin_framework_steps.py -v

# Run by marker
pytest tests/ -m "httpbin" -v
pytest tests/ -m "api" -v
pytest tests/ -m "ui" -v
pytest tests/ -m "smoke" -v

# Run with HTML report
pytest tests/ -v --html=reports/report.html

# Run specific scenario (by name substring)
pytest tests/ -v -k "pizza order"

# Run with detailed output
pytest tests/ -v -s --tb=long

# Run headless
# (modify configuration/environments/qa.ini: headless=true)
pytest tests/ -v
```

### Using Runner Scripts

**Windows:**
```batch
run_tests.bat
```

**Linux/Mac:**
```bash
./run_tests.sh
```

---

## Reports

### Output Location

All reports are generated in the `reports/` directory.

### Available Reports

| Report | Command | Output |
|--------|---------|--------|
| Console | `pytest tests/ -v` | Terminal output |
| HTML | `pytest --html=reports/report.html` | HTML file |
| Log | Automatic | `reports/test.log` |

### HTML Report

```bash
pytest tests/ -v --html=reports/report.html --self-contained-html
```

Opens in browser with:
- Test summary (passed/failed/skipped)
- Individual test results
- Failure screenshots (if configured)
- Execution time per test

---

## Component Workflow

### Complete Test Flow

```
┌─────────────────────────────────────────────────────────────────────────┐
│ 1. pytest discovers tests in tests/step_defs/test_*.py                 │
└──────────────────────────────────┬──────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ 2. scenarios() loads features from features/*.feature                   │
└──────────────────────────────────┬──────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ 3. Session fixtures initialize:                                         │
│    - PlaywrightManager.start() → Unified Playwright instance            │
│    - ConfigReader.load_all_configs() → Configuration loaded             │
│    - LoggerFactory.get_logger() → Logger ready                          │
└──────────────────────────────────┬──────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ 4. For each Scenario:                                                   │
│    ┌────────────────────────────────────────────────────────────────┐   │
│    │ a. Function fixtures create:                                    │   │
│    │    - page (Playwright Page)                                     │   │
│    │    - playwright_api_client (API wrapper)                        │   │
│    │    - test_data {} (empty dictionary)                            │   │
│    └────────────────────────────────────────────────────────────────┘   │
│    ┌────────────────────────────────────────────────────────────────┐   │
│    │ b. Custom fixtures create:                                      │   │
│    │    - httpbin_forms_page = HTTPBinFormsPage(page)                │   │
│    │    - httpbin_api = HTTPBinAPI(playwright_api_client)            │   │
│    └────────────────────────────────────────────────────────────────┘   │
│    ┌────────────────────────────────────────────────────────────────┐   │
│    │ c. Execute steps in order:                                      │   │
│    │    Given → When → Then                                          │   │
│    │    - Page Objects handle UI actions                             │   │
│    │    - API Objects handle HTTP requests                           │   │
│    │    - test_data shares state between steps                       │   │
│    └────────────────────────────────────────────────────────────────┘   │
│    ┌────────────────────────────────────────────────────────────────┐   │
│    │ d. Assert results in Then steps                                 │   │
│    └────────────────────────────────────────────────────────────────┘   │
│    ┌────────────────────────────────────────────────────────────────┐   │
│    │ e. Function fixtures cleanup:                                   │   │
│    │    - page.close()                                               │   │
│    │    - context.close()                                            │   │
│    └────────────────────────────────────────────────────────────────┘   │
└──────────────────────────────────┬──────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ 5. Session fixtures cleanup:                                            │
│    - PlaywrightManager.dispose() → Browsers closed                      │
└─────────────────────────────────────────────────────────────────────────┘
```

### Data Flow Between Steps

```
@given('I am logged in')          →  test_data['user'] = "John"
          │
          ▼
@when('I place an order')         →  test_data['order_id'] = 12345
          │
          ▼
@then('the order is confirmed')   ←  assert test_data['order_id'] == 12345
```

---

## Adding New Tests

### Step 1: Create Feature File

```gherkin
# features/my_feature.feature

@myfeature @smoke
Feature: My New Feature

  Background:
    Given the application is ready

  @ui
  Scenario: Test UI scenario
    Given I am on the home page
    When I click the login button
    Then I should see the login form
```

### Step 2: Create Page Object

```python
# pageobjects/pw_actions/MyPage.py

from collab.ui.base.base_page_playwright import BasePagePlaywright

class MyPage(BasePagePlaywright):
    btn_login = "css_selector|button.login"
    frm_login = "id|login-form"
    
    def __init__(self, page):
        super(MyPage, self).__init__(page)
    
    def click_login_button(self):
        self.do.click(self.btn_login)
        return self
```

### Step 3: Create Verification Class

```python
# pageobjects/pw_verifications/MyPageVerification.py

from projects.project_playwright_bdd.pageobjects.pw_actions.MyPage import MyPage

class MyPageVerification(MyPage):
    def __init__(self, page):
        super(MyPageVerification, self).__init__(page)
    
    def is_present_login_form(self):
        return self.verify.is_present(self.frm_login)
```

### Step 4: Create Step Definitions

```python
# tests/step_defs/test_my_steps.py

import pytest
from pytest_bdd import scenarios, given, when, then
from projects.project_playwright_bdd.pageobjects.pw_actions.MyPage import MyPage
from projects.project_playwright_bdd.pageobjects.pw_verifications.MyPageVerification import MyPageVerification

scenarios('../features/my_feature.feature')

@pytest.fixture
def my_page(page):
    return MyPage(page)

@pytest.fixture
def my_page_verification(page):
    return MyPageVerification(page)

@given('the application is ready')
def app_ready(logger):
    logger.info("Application ready")

@given('I am on the home page')
def on_home_page(page, logger):
    page.goto("https://example.com")
    page.wait_for_load_state("networkidle")

@when('I click the login button')
def click_login(my_page, logger):
    my_page.click_login_button()

@then('I should see the login form')
def verify_login_form(my_page_verification, logger):
    assert my_page_verification.is_present_login_form()
```

### Step 5: Add Marker to pytest.ini

```ini
markers =
    myfeature: My new feature tests
```

### Step 6: Run Tests

```bash
pytest tests/step_defs/test_my_steps.py -v
```

---

## Best Practices

### 1. Feature Files
- One feature per file
- Use descriptive scenario names
- Group related scenarios with Background
- Use appropriate markers

### 2. Page Objects
- One Page Object per page/component
- Keep locators as class attributes
- Use fluent pattern (return `self`)
- Create composite methods for common flows

### 3. Step Definitions
- Keep steps small and focused
- Use `test_data` fixture to share data between steps
- Log important actions
- Use parsers for parameterized steps

### 4. Fixtures
- Use appropriate scope (session vs function)
- Clean up resources in fixtures
- Create domain-specific fixtures in step_defs files

### 5. Locators
- Prefer stable locators (id > name > css_selector > xpath)
- Use descriptive names with prefixes
- Avoid brittle locators (indexes, absolute paths)

### 6. Assertions
- Keep assertions in Then steps only
- Provide clear failure messages
- Use verification methods from Page Objects

---

## Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Set `$env:PYTHONPATH` correctly |
| Step not found | Ensure `scenarios()` points to correct feature file |
| Browser not launching | Check `configuration/environments/qa.ini` settings |
| API 403 errors | Check User-Agent headers in API fixtures |
| Timeout errors | Increase timeout in qa.ini or add explicit waits |

### Debug Mode

```bash
# Show print statements and detailed output
pytest tests/ -v -s --tb=long

# Drop to debugger on failure
pytest tests/ -v --pdb

# Run single test with maximum verbosity
pytest tests/ -v -s -k "test_name" --tb=long
```

---

## Quick Reference

```bash
# Setup
.venv\Scripts\activate
$env:PYTHONPATH = "c:\path\to\hcsc_simplified\src"
cd src\projects\project_playwright_bdd

# Run tests
pytest tests/ -v                    # All tests
pytest tests/ -m "httpbin" -v       # HTTPBin tests
pytest tests/ -m "smoke" -v         # Smoke tests
pytest tests/ -m "api" -v           # API tests
pytest tests/ -m "ui" -v            # UI tests

# Reports
pytest tests/ -v --html=reports/report.html

# Debug
pytest tests/ -v -s --pdb
```

---

**Last Updated:** January 2026  
**Framework Version:** 1.0  
**Python Version:** 3.11+  
**Playwright Version:** 1.40+
