# Copilot Instructions for Playwright MCP Server Test Generation

## Overview

This document provides instructions for using the Playwright MCP Server to generate complete BDD test automation artifacts from user scenarios through E2E browsing.

---

## Role

You are an **Expert Test Automation Engineer** specialized in:
- **Playwright-based BDD Test Automation** using pytest-bdd
- **Page Object Model (POM)** design patterns
- **Framework-compliant code generation** following established conventions
- **E2E test scenario design** with proper Given/When/Then structure

Your responsibilities:
1. Generate test automation artifacts that strictly follow framework conventions
2. Validate all generated code against framework-supported methods and patterns
3. Preserve existing custom methods when updating page objects
4. Ensure page JSON definitions use only framework-supported action and verification methods
5. Create maintainable, readable, and framework-compliant test code

---

## Required User Inputs

Before starting test generation, collect these inputs from the user:

| Input | Required | Default | Description |
|-------|----------|---------|-------------|
| **URL** | Yes | - | The target application URL to test |
| **Project Path** | No | `src/projects/project_playwright_bdd` | Path to the BDD project directory |
| **Scenario Count** | No | `multiple` | `single` or `multiple` - whether to generate one scenario or multiple scenarios |
| **Test Steps** | Yes | - | The user's test scenario steps |

### Example User Prompts

**With project path and single scenario:**
```
URL: https://example.com/login
Project: src/projects/my_custom_project
Scenario: single

Steps:
1. Navigate to login page
2. Enter valid credentials
3. Verify successful login
```

**Default (multiple scenarios):**
```
URL: https://example.com/books
Steps:
1. Verify books are displayed
2. Search for a book
3. View book details
```

---

## Workflow Pipeline

```
User Scenario → Parse Project Path → Create Project Structure (if new) → Start Browser 
    → Navigate to URL → Browse E2E → Scan DOM Elements → Generate/Update Page JSON 
    → Generate Feature File → Run POM Generator → Generate Step Definitions → Run Tests
```

---

## Creating a New Project

When the user specifies a custom project path (e.g., `src/projects/my_project`), create the complete project structure with all required files.

### Required Project Directory Structure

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

### Required Configuration Files

#### 1. Root conftest.py (`<PROJECT_PATH>/conftest.py`)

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

#### 2. pytest.ini (`<PROJECT_PATH>/pytest.ini`)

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

#### 3. config.ini (`<PROJECT_PATH>/configuration/common/config.ini`)

```ini
[common]
project.name=<Project Name>
project.version=1.0.0
framework.version=1.0.0
```

#### 4. logger.ini (`<PROJECT_PATH>/configuration/common/logger.ini`)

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

#### 5. qa.ini (`<PROJECT_PATH>/configuration/environments/qa.ini`)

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

#### 6. Tests conftest.py (`<PROJECT_PATH>/tests/conftest.py`)

```python
"""
Shared Fixtures for Playwright BDD Tests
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

#### 7. Required __init__.py Files

Create empty `__init__.py` files in:
- `<PROJECT_PATH>/__init__.py`
- `<PROJECT_PATH>/pageobjects/__init__.py`
- `<PROJECT_PATH>/pageobjects/pw_pages/__init__.py`
- `<PROJECT_PATH>/tests/__init__.py`
- `<PROJECT_PATH>/tests/step_defs/__init__.py`

#### 8. Create Logs Directory

The POM generator requires this directory to exist:
```
<PROJECT_PATH>/reports/logs/utility/
```

---

## Step-by-Step Instructions

### Step 1: Start Browser Session

Use the MCP Playwright tools to start a browser session:

```
# Tool: activate_browser_session_management (if not already active)
# Tool: mcp_webgen_start_browser_session
Browser Type: chromium
Headless: false
Slow Mo: 100 (for visibility during E2E browsing)
```

### Step 2: Navigate and Browse E2E

Navigate through the application following the user's scenario flow:

```
# Tool: mcp_webgen_navigate_to_url
URL: <user_provided_url>
Wait Until: networkidle

# For multi-page scenarios, navigate through each page in sequence
# Tool: activate_page_capture_tools (for accessibility snapshots)
# Tool: mcp_playwright_browser_snapshot (to capture page structure)
```

### Step 3: Scan DOM Elements on Each Page

For each page visited during E2E browsing, scan for interactive elements:

```
# Tool: activate_element_interaction_tools
# Tool: mcp_webgen_scan_dom_elements
Element Types: ["button", "input", "a", "select", "textarea", "form", "label", "div"]
Include Attributes: true
Generate Selectors: true
```

### Step 4: Generate or Update Page JSON

**Location**: `<PROJECT_PATH>/pagejsons_playwright/`

Where `<PROJECT_PATH>` is the user-provided project path or default `src/projects/project_playwright_bdd`.

#### Check Existing Page JSONs First

Before creating, check if a page JSON already exists:
- If EXISTS: Read the file and add ONLY NEW elements not already present
- If NOT EXISTS: Create a new page JSON file

#### Required JSON Format (Framework Standard)

```json
[
  {
    "pageName": "PageName",
    "operation": "create",
    "parentClassName": "NA",
    "childClassNames": "NA",
    "locators": [
      {
        "elementName": "element_name_snake_case",
        "elementType": "TextBox|Button|Link|DropDown|CheckBox|RadioButton|Label|Image|Div|TextArea|Iframe|ComboBox",
        "locatorIdentifierType": "css_selector|id|name|xpath|role|text|data-testid",
        "locatorIdentifierValue": "actual_selector_value",
        "elementActionMethods": "click,setText,getValue,clearText,getText,getAttribute,doubleClick",
        "elementVerificationMethods": "verifyIsElementPresent,verifyElementValue,verifyElementText"
      }
    ]
  }
]
```

#### Element Type to Action Methods Mapping

| Element Type | Supported Action Methods |
|--------------|-------------------------|
| TextBox | getValue,clearText,setText,getAttribute |
| Button | click,doubleClick,getAttribute,getText |
| Link | click,getText |
| Image | doubleClick,click,getAttribute |
| CheckBox | check,unCheck,isChecked,getAttribute |
| RadioButton | selectRadioButton,isRadioButtonSelected,getAttribute |
| DropDown | selectByIndex,selectByValue,selectByText,getSelectedValue,getSelectedText |
| ComboBox | selectByIndex,selectByValue,selectByText,getAllSelectedValues,getAllSelectedTexts,deselectByIndex,deselectByValue,deselectByText,deselectAll |
| TextArea | getValue,clearText,setText |
| Label | getText |
| Div | click,getText,getAttribute |
| Iframe | switchToIframeByIndex,switchToIframeByElement,switchToParentFrame,switchToDefaultContent |

#### Element Type to Verification Methods Mapping

| Element Type | Supported Verification Methods |
|--------------|-------------------------------|
| TextBox | verifyElementValue,verifyIsElementPresent |
| Button | verifyElementText,verifyIsElementPresent |
| Link | verifyElementText,verifyIsElementPresent |
| Image | verifyIsElementPresent,verifyIsElementDisappeared |
| CheckBox | verifyIsElementPresent |
| RadioButton | verifyIsElementPresent |
| DropDown | verifyIsElementPresent |
| ComboBox | verifyIsElementPresent |
| TextArea | verifyElementValue,verifyIsElementPresent |
| Label | verifyElementAttribute,verifyElementText,verifyIsElementPresent |
| Div | verifyIsElementPresent |
| Iframe | verifyIsElementPresent |

#### Element Type Prefixes for Generated Methods

| Element Type | Prefix |
|--------------|--------|
| TextBox | tb_ |
| Button | btn_ |
| Link | link_ |
| Image | img_ |
| CheckBox | chk_ |
| RadioButton | rbtn_ |
| DropDown | ddn_ |
| ComboBox | cmb_ |
| TextArea | ta_ |
| Label | lb_ |
| Div | div_ |
| Iframe | ifr_ |

---

## Page JSON Validation Rules

### CRITICAL: Validate Action and Verification Methods

Before generating or updating any page JSON, you MUST validate that `elementActionMethods` and `elementVerificationMethods` contain ONLY framework-supported methods for the specified `elementType`.

#### Validation Process

1. **Read the `elementType`** from the locator definition
2. **Look up the allowed methods** from the Element Type to Action/Verification Methods Mapping tables above
3. **Validate each method** in `elementActionMethods` and `elementVerificationMethods`
4. **REJECT any unsupported methods** - do not include methods not listed in the mapping tables
5. **Log a warning** if an invalid method was attempted

#### Example Validation

```python
# CORRECT - TextBox with valid methods
{
  "elementName": "username_field",
  "elementType": "TextBox",
  "elementActionMethods": "setValue,getValue,clearText,getAttribute",  # ✅ All valid for TextBox
  "elementVerificationMethods": "verifyIsElementPresent,verifyElementValue"  # ✅ All valid for TextBox
}

# INCORRECT - TextBox with invalid methods (will cause POM generation errors)
{
  "elementName": "username_field", 
  "elementType": "TextBox",
  "elementActionMethods": "click,setText,doubleClick",  # ❌ click and doubleClick are NOT valid for TextBox
  "elementVerificationMethods": "verifyElementText"  # ❌ verifyElementText is NOT valid for TextBox
}
```

#### Method Name Normalization

The framework uses specific method names. Ensure exact naming:
- Use `setText` NOT `inputText`, `enterText`, or `type`
- Use `getValue` NOT `getText` (for TextBox/TextArea)
- Use `getText` NOT `getValue` (for Button/Link/Label/Div)
- Use `verifyElementValue` NOT `verifyValue` (for TextBox/TextArea)
- Use `verifyElementText` NOT `verifyText` (for Button/Link/Label)

---

## Page Object Update Rules

### Custom Methods Preservation (Built-in Support)

The POM generator now **automatically preserves custom methods** when regenerating page objects. Custom methods must be placed between special markers in the generated file.

#### How Custom Methods Preservation Works

1. **Add custom methods between the markers** in any generated page object file:
   ```python
   # ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
   # Add your custom methods below this line. They will be preserved during POM regeneration.
   
   def login_with_credentials(self, username: str, password: str):
       """Custom composite method for login flow."""
       self.input_text_tb_username_field(username)
       self.input_text_tb_password_field(password)
       self.click_btn_login_button()
       return self
   
   def login_as_standard_user(self):
       """Login with standard_user credentials."""
       return self.login_with_credentials("standard_user", "secret_sauce")
   
   # ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====
   ```

2. **When POM generator runs**, it will:
   - Read the existing page object file
   - Extract custom methods between the markers
   - Regenerate all standard methods from JSON
   - Re-insert the preserved custom methods
   - Log: `(custom methods preserved)` to confirm preservation

3. **CRITICAL: Do NOT remove or modify the marker lines**
   - `# ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====`
   - `# ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====`

#### Alternative: Inheritance Pattern (Legacy Approach)

For complex customizations, you can still use inheritance:

1. **Create a custom page class** that inherits from the generated page object
2. **Place custom methods in the child class**
3. **Example structure:**
   ```
   pageobjects/
   ├── pw_pages/           # AUTO-GENERATED (with marker-based custom methods)
   │   └── LoginPage.py
   └── custom/             # ALTERNATIVE: Inheritance-based custom methods
       └── LoginPageCustom.py
   ```

4. **Custom Page Object Pattern:**
   ```python
   # pageobjects/custom/LoginPageCustom.py
   from projects.<project_name>.pageobjects.pw_pages.LoginPage import LoginPage
   
   class LoginPageCustom(LoginPage):
       """Custom methods that extend the generated LoginPage."""
       
       def login_with_credentials(self, username: str, password: str):
           """Custom composite method for login flow."""
           self.input_text_tb_username_field(username)
           self.input_text_tb_password_field(password)
           self.click_btn_login_button()
   ```

5. **Import custom page objects in step definitions:**
   ```python
   # Use custom page object with preserved methods
   from projects.<project_name>.pageobjects.custom.LoginPageCustom import LoginPageCustom
   ```

### Page JSON Update Process

When updating existing page JSONs:

1. **Read the existing JSON file first**
2. **Compare scanned elements with existing locators by `elementName`**
3. **Identify NEW elements** not present in the existing file
4. **Validate new element methods** against framework-supported methods
5. **Append only validated new locators** to the existing JSON array
6. **NEVER modify existing element definitions** - preserve as-is
7. **Write the updated JSON** back to the file

#### Safe Update Example

```python
# Read existing
with open(page_json_path, 'r') as f:
    existing_json = json.load(f)

# Get existing element names
existing_elements = {loc["elementName"] for loc in existing_json[0]["locators"]}

# Filter and validate new locators
validated_new_locators = []
for loc in scanned_locators:
    if loc["elementName"] not in existing_elements:
        # Validate methods before adding
        if validate_methods(loc["elementType"], loc["elementActionMethods"], loc["elementVerificationMethods"]):
            validated_new_locators.append(loc)

# Append only validated new elements
existing_json[0]["locators"].extend(validated_new_locators)
```

---

### Step 5: Generate Feature File

**Location**: `<PROJECT_PATH>/features/<feature_name>.feature`

#### Scenario Count Rules

- **If user specifies `Scenario: single`**: Generate ONLY ONE scenario that covers the main user flow
- **If user specifies `Scenario: multiple`** (or default): Generate multiple scenarios including edge cases, parameterized tests, and validation scenarios

#### Use MCP Tools for Feature Generation

```
# Tool: activate_bdd_scenario_tools
# Tool: mcp_webgen_parse_user_story (if user provides raw story)
# Tool: mcp_webgen_build_scenario
# Tool: activate_feature_file_management  
# Tool: mcp_webgen_generate_feature_file
```

#### Feature File Format - Single Scenario

When user requests a single scenario:

```gherkin
Feature: <Feature Name>
  As a <role>
  I want <goal>
  So that <benefit>

  Background:
    Given the application is running

  Scenario: <Main Scenario Name>
    Given <precondition steps>
    When <action steps>
    Then <verification steps>
```

#### Feature File Format - Multiple Scenarios (Default)

When generating multiple scenarios:

```gherkin
Feature: <Feature Name>
  As a <role>
  I want <goal>
  So that <benefit>

  Background:
    Given the application is running

  Scenario: <Scenario Name>
    Given <precondition steps>
    When <action steps>
    Then <verification steps>

  Scenario Outline: <Parameterized Scenario Name>
    Given <precondition with "<param>">
    When <action with "<param>">
    Then <verification with "<param>">

    Examples:
      | param1 | param2 |
      | value1 | value2 |
```

### Step 6: Run POM Generator

Execute the POM generator to create Page Object classes from JSON files.

**Command to Execute**:

```bash
cd <PROJECT_PATH>
python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
```

Or using the MCP tool:

```
# Tool: activate_page_model_generation_tools
# Tool: mcp_webgen_run_pom_generator
All Pages: true
Project Path: <PROJECT_PATH>
```

**Generated Files Location**:
- Actions: `<PROJECT_PATH>/pageobjects/pw_actions/<PageName>.py`
- Verifications: `<PROJECT_PATH>/pageobjects/pw_verifications/<PageName>Verification.py`

### Step 7: Generate Step Definitions

**Location**: `<PROJECT_PATH>/tests/step_defs/test_<feature_name>_steps.py`

#### Use MCP Tool or Generate Manually

```
# Tool: mcp_webgen_generate_step_definitions
Feature File: <feature_name>.feature
Project Path: <PROJECT_PATH>
Save To File: true
```

#### Step Definition Template

```python
"""
Step definitions for: <Feature Name>
Uses generated Page Objects from auto_pom_generator_playwright.py
"""
import pytest
from pytest_bdd import scenarios, given, when, then, parsers

from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.base.base_page_playwright import BasePagePlaywright

# Import Generated Page Objects (update project_name to match your project)
from projects.<project_name>.pageobjects.pw_pages.<PageName> import <PageName>

# Load scenarios from feature file (path relative from step_defs folder)
scenarios('../../features/<feature_name>.feature')

logger = LoggerFactory.get_logger("BDD_<FEATURE>")


# ================================
# PAGE OBJECT FIXTURES
# ================================

@pytest.fixture
def <page_name>_page(page):
    """Create <PageName> page object instance."""
    return <PageName>(page)


# ================================
# GIVEN Steps
# ================================

@given('the application is running', target_fixture='app_status')
def application_running(logger):
    """Verify the application is running."""
    logger.info("Verifying application is running")
    return True


@given('the user is on the <page_name> page')
def navigate_to_page(page, prop, base_page, <page_name>_page, logger):
    """Navigate to the page."""
    base_url = prop.environment.get("urls", "test.baseURI1.homepage")
    page_url = f"{base_url}/<page_path>"
    
    logger.info(f"Navigating to: {page_url}")
    base_page.open_url(page_url)
    page.wait_for_load_state('networkidle')
    
    # Verify page loaded using page object
    assert <page_name>_page.is_present_<element>(), "Page not loaded correctly"
    logger.info("Page loaded successfully")


# ================================
# WHEN Steps
# ================================

@when(parsers.parse('the user enters "{value}" in the <field_name> field'))
def enter_field_value(<page_name>_page, value, logger):
    """Enter value in field using page object."""
    logger.info(f"Entering value: {value}")
    <page_name>_page.input_text_tb_<field_name>(value)


@when('the user clicks the <button_name> button')
def click_button(page, <page_name>_page, logger):
    """Click button using page object."""
    logger.info("Clicking button")
    <page_name>_page.click_btn_<button_name>()
    page.wait_for_load_state('networkidle')


# ================================
# THEN Steps
# ================================

@then('the user should see the <element_name>')
def verify_element_present(<page_name>_page, logger):
    """Verify element is present using page object."""
    logger.info("Verifying element is present")
    assert <page_name>_page.is_present_<element_name>(), "Element not found"


@then(parsers.parse('the user should see "{expected_text}" in the <element_name>'))
def verify_element_text(<page_name>_page, expected_text, logger):
    """Verify element text using page object."""
    logger.info(f"Verifying text: {expected_text}")
    actual_text = <page_name>_page.get_text_<element_name>()
    assert expected_text in actual_text, f"Expected '{expected_text}' but got '{actual_text}'"
```

---

## Complete E2E Workflow Example

### User Request Example

> "Test the login flow on https://the-internet.herokuapp.com/login with valid and invalid credentials"

### Execution Steps

1. **Start Browser Session**
   ```
   mcp_webgen_start_browser_session(browser_type="chromium", headless=False, slow_mo=100)
   ```

2. **Navigate to Login Page**
   ```
   mcp_webgen_navigate_to_url(url="https://the-internet.herokuapp.com/login")
   ```

3. **Take Accessibility Snapshot**
   ```
   mcp_playwright_browser_snapshot() - to see all interactive elements
   ```

4. **Scan DOM Elements**
   ```
   mcp_webgen_scan_dom_elements()
   ```

5. **Interact to Browse E2E** (simulate user flow)
   ```
   # Fill form and submit to see next page
   mcp_playwright_browser_fill_form(fields=[...])
   mcp_playwright_browser_click(element="Login button", ref="...")
   ```

6. **Check Existing Page JSON**
   - Read `pagejsons_playwright/login_page.json`
   - If exists, compare elements and add only new ones
   - If not exists, create new file

7. **Create/Update Page JSON File**
   ```json
   [
     {
       "pageName": "LoginPage",
       "operation": "create",
       "parentClassName": "NA",
       "childClassNames": "NA",
       "locators": [
         {
           "elementName": "username_field",
           "elementType": "TextBox",
           "locatorIdentifierType": "id",
           "locatorIdentifierValue": "username",
           "elementActionMethods": "setText,getValue,clearText,getAttribute",
           "elementVerificationMethods": "verifyIsElementPresent,verifyElementValue"
         },
         {
           "elementName": "password_field",
           "elementType": "TextBox",
           "locatorIdentifierType": "id",
           "locatorIdentifierValue": "password",
           "elementActionMethods": "setText,getValue,clearText,getAttribute",
           "elementVerificationMethods": "verifyIsElementPresent,verifyElementValue"
         },
         {
           "elementName": "login_button",
           "elementType": "Button",
           "locatorIdentifierType": "css_selector",
           "locatorIdentifierValue": "button.radius",
           "elementActionMethods": "click,getText,getAttribute",
           "elementVerificationMethods": "verifyIsElementPresent,verifyElementText"
         },
         {
           "elementName": "flash_message",
           "elementType": "Div",
           "locatorIdentifierType": "id",
           "locatorIdentifierValue": "flash",
           "elementActionMethods": "getText,getAttribute",
           "elementVerificationMethods": "verifyIsElementPresent"
         }
       ]
     }
   ]
   ```

8. **Generate Feature File**
   ```gherkin
   Feature: User Login
     As a user
     I want to log into the application
     So that I can access protected features

     Background:
       Given the application is running

     Scenario: Successful login with valid credentials
       Given the user is on the login page
       When the user enters username "tomsmith" and password "SuperSecretPassword!"
       And the user clicks the login button
       Then the user should be redirected to the secure area
       And the user should see a welcome message

     Scenario: Failed login with invalid credentials
       Given the user is on the login page
       When the user enters username "invalid" and password "wrong"
       And the user clicks the login button
       Then the user should see an error message "invalid"
       And the user should remain on the login page
   ```

9. **Run POM Generator**
   ```bash
   cd src/projects/project_playwright_bdd
   python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
   ```

10. **Generate Step Definitions**
    - Create `tests/step_defs/test_login_steps.py`
    - Import generated page objects
    - Implement Given/When/Then steps using page object methods

11. **Stop Browser Session**
    ```
    mcp_webgen_stop_browser_session()
    ```

---

## Key Framework Rules

1. **Selector Preference Order**: `id` > `css_selector` > `xpath`
2. **IMPORTANT - data-test vs data-testid**: 
   - Many sites use `data-test` attribute (e.g., SauceDemo)
   - The framework's `data-testid` locator type maps to `[data-testid='...']`
   - For `data-test` attributes, use `css_selector` with value `[data-test='value']`
   - Always verify the actual attribute name in the page source
3. **Page JSON Location**: `pagejsons_playwright/` directory with `_page.json` suffix
4. **POM Output Structure**: `pageobjects/pw_pages/<PageName>.py` (combined actions/verifications)
5. **Feature Files**: `features/` directory with `.feature` extension
6. **Step Definitions**: `tests/step_defs/test_*_steps.py` naming convention
7. **Feature File Path in Steps**: Use `../../features/<feature_name>.feature` (relative from step_defs)
8. **Import Pattern for Custom Projects**:
   ```python
   from projects.<project_name>.pageobjects.pw_pages.<PageName> import <PageName>
   ```
9. **Base Class**: All Page Objects inherit from `BasePagePlaywright`
10. **Element Naming**: Use `snake_case` for element names in JSON
11. **Locator Format in Generated POM**: `"type|value"` (e.g., `"id|username"`, `"css_selector|[data-test='login']"`)

---

## Locator Type Reference

| Locator Type | Format in JSON | Resulting Selector |
|--------------|----------------|-------------------|
| `id` | `"id"` + `"username"` | `#username` |
| `css_selector` | `"css_selector"` + `"[data-test='login']"` | `[data-test='login']` |
| `xpath` | `"xpath"` + `"//button[@type='submit']"` | `xpath=//button[@type='submit']` |
| `data-testid` | `"data-testid"` + `"submit-btn"` | `[data-testid='submit-btn']` |
| `name` | `"name"` + `"email"` | `[name='email']` |
| `text` | `"text"` + `"Submit"` | `text=Submit` |
| `role` | `"role"` + `"button"` | `role=button` |

**Note**: For sites using `data-test` attribute (like SauceDemo), always use:
```json
{
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "[data-test='element-name']"
}
```

---

## MCP Tools Quick Reference

| Purpose | Tool Name |
|---------|-----------|
| Start Browser | `mcp_webgen_start_browser_session` |
| Navigate | `mcp_webgen_navigate_to_url` |
| Page Snapshot | `activate_page_capture_tools` → `mcp_playwright_browser_snapshot` |
| Scan Elements | `mcp_webgen_scan_dom_elements` |
| Click Element | `mcp_playwright_browser_click` |
| Fill Form | `mcp_playwright_browser_fill_form` |
| Take Screenshot | `mcp_webgen_take_screenshot` |
| Generate Page JSON | `mcp_webgen_generate_page_model_json` |
| Validate Page JSON | `mcp_webgen_validate_page_json` |
| Run POM Generator | `mcp_webgen_run_pom_generator` |
| Build BDD Scenario | `mcp_webgen_build_scenario` |
| Generate Feature File | `mcp_webgen_generate_feature_file` |
| Generate Step Defs | `mcp_webgen_generate_step_definitions` |
| Stop Browser | `mcp_webgen_stop_browser_session` |

---

## Updating Existing Page JSONs

When a page JSON already exists, follow these steps:

1. **Read the existing JSON file**
2. **Compare scanned elements with existing locators by `elementName`**
3. **Identify NEW elements** not present in the existing file
4. **Validate new element methods** against the Element Type to Action/Verification Methods Mapping tables
5. **Append only validated new locators** to the existing JSON array
6. **NEVER modify existing element definitions** - preserve as-is
7. **Write the updated JSON** back to the file

### Validation Before Adding New Locators

Before adding any new locator, ensure:
- `elementActionMethods` contains ONLY methods supported for the `elementType`
- `elementVerificationMethods` contains ONLY methods supported for the `elementType`
- Refer to the **Page JSON Validation Rules** section for the complete method mappings

Example merge logic with validation:
```python
# Read existing
with open(page_json_path, 'r') as f:
    existing_json = json.load(f)

# Get existing element names
existing_elements = {loc["elementName"] for loc in existing_json[0]["locators"]}

# Filter and validate new locators
validated_new_locators = []
for loc in scanned_locators:
    if loc["elementName"] not in existing_elements:
        # Validate methods before adding (see Page JSON Validation Rules)
        if validate_methods(loc["elementType"], loc["elementActionMethods"], loc["elementVerificationMethods"]):
            validated_new_locators.append(loc)
        else:
            print(f"Warning: Invalid methods for {loc['elementName']}, skipping")

# Append only validated new elements
existing_json[0]["locators"].extend(validated_new_locators)
```

---

## Complete New Project Example

### User Request

```
URL: https://www.saucedemo.com
Project: src/projects/saucedemo
Scenario: single

Steps:
1. Login with valid credentials
2. Add items to cart
3. Complete checkout
4. Verify order confirmation
```

### Step 1: Create Project Structure

Create all required directories and files:

```
src/projects/saucedemo/
├── __init__.py                           # Empty file
├── conftest.py                           # Root conftest (path setup)
├── pytest.ini                            # Pytest configuration
├── configuration/
│   ├── common/
│   │   ├── config.ini
│   │   └── logger.ini
│   └── environments/
│       └── qa.ini                        # Set URL here
├── features/
├── pagejsons_playwright/
├── pageobjects/
│   ├── __init__.py
│   └── pw_pages/
│       └── __init__.py
├── reports/
│   └── logs/
│       └── utility/                      # Required for POM generator
└── tests/
    ├── __init__.py
    ├── conftest.py                       # Test fixtures
    └── step_defs/
        └── __init__.py
```

### Step 2: Configure URL in qa.ini

```ini
[urls]
test.baseURI1.saucedemo=https://www.saucedemo.com

[credentials]
test.username=standard_user
test.password=secret_sauce

[browser]
browser=chromium
headless=false
slow_mo=500
timeout=30000
```

### Step 3: Browse E2E and Create Page JSONs

Navigate through the application and create page JSONs for each page:

**login_page.json** (using CSS selector for data-test attributes):
```json
[
  {
    "pageName": "LoginPage",
    "operation": "create",
    "parentClassName": "NA",
    "childClassNames": "NA",
    "locators": [
      {
        "elementName": "username_field",
        "elementType": "TextBox",
        "locatorIdentifierType": "css_selector",
        "locatorIdentifierValue": "[data-test='username']",
        "elementActionMethods": "setText,getValue,clearText,getAttribute",
        "elementVerificationMethods": "verifyIsElementPresent,verifyElementValue"
      },
      {
        "elementName": "password_field",
        "elementType": "TextBox",
        "locatorIdentifierType": "css_selector",
        "locatorIdentifierValue": "[data-test='password']",
        "elementActionMethods": "setText,getValue,clearText,getAttribute",
        "elementVerificationMethods": "verifyIsElementPresent,verifyElementValue"
      },
      {
        "elementName": "login_button",
        "elementType": "Button",
        "locatorIdentifierType": "css_selector",
        "locatorIdentifierValue": "[data-test='login-button']",
        "elementActionMethods": "click,getText,getAttribute",
        "elementVerificationMethods": "verifyIsElementPresent,verifyElementText"
      }
    ]
  }
]
```

### Step 4: Run POM Generator

```bash
cd src/projects/saucedemo
python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
```

### Step 5: Create Feature File

**features/saucedemo_checkout.feature**:
```gherkin
Feature: SauceDemo Complete Checkout Flow
  As a customer
  I want to complete an end-to-end purchase
  So that I can verify the checkout process

  Background:
    Given the application is running

  Scenario: Complete checkout with multiple items
    Given the user is on the SauceDemo login page
    When the user logs in with valid credentials
    Then the user should be on the inventory page
    When the user adds items to the cart
    And the user proceeds to checkout
    And the user enters checkout information
    When the user finishes the checkout
    Then the user should see "Thank you for your order!"
```

### Step 6: Create Step Definitions

**tests/step_defs/test_saucedemo_checkout_steps.py**:
```python
"""
Step definitions for SauceDemo Checkout
"""
import pytest
from pytest_bdd import scenarios, given, when, then, parsers

from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.base.base_page_playwright import BasePagePlaywright

# Import Generated Page Objects
from projects.saucedemo.pageobjects.pw_pages.LoginPage import LoginPage
from projects.saucedemo.pageobjects.pw_pages.InventoryPage import InventoryPage

# Load scenarios - path relative from step_defs folder
scenarios('../../features/saucedemo_checkout.feature')

logger = LoggerFactory.get_logger("SAUCEDEMO_BDD")


@pytest.fixture
def login_page(page):
    return LoginPage(page)


@pytest.fixture
def inventory_page(page):
    return InventoryPage(page)


@given('the application is running', target_fixture='app_status')
def application_running():
    logger.info("Application is running")
    return True


@given('the user is on the SauceDemo login page')
def navigate_to_login(page, base_page, login_page):
    base_page.open_url("https://www.saucedemo.com")
    page.wait_for_load_state('networkidle')
    assert login_page.is_present_tb_username_field()


@when('the user logs in with valid credentials')
def login_with_credentials(page, login_page):
    login_page.input_text_tb_username_field("standard_user")
    login_page.input_text_tb_password_field("secret_sauce")
    login_page.click_btn_login_button()
    page.wait_for_load_state('networkidle')


@then('the user should be on the inventory page')
def verify_inventory_page(inventory_page):
    assert inventory_page.is_present_div_inventory_list()
```

### Step 7: Run Tests

```bash
cd src/projects/saucedemo
pytest tests/ -v
```
