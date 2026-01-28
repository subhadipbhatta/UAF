# Complete Examples

## Examples Using Wait Actions and Locator Chaining

### Example 1: Search and Select Patient (Dynamic Locator with Wait and Chaining)

**Scenario:** Search for a patient by name and click the first matching result.

**Page JSON:**
```json
[
  {
    "pageName": "PatientSearchPage",
    "operation": "create",
    "parentClassName": "NA",
    "childClassNames": "NA",
    "locators": [
      {
        "elementName": "search_input",
        "elementType": "TextBox",
        "locatorIdentifierType": "role",
        "locatorIdentifierValue": "searchbox[name='Search patients...']",
        "elementActionMethods": "setText,getValue,clearText",
        "elementVerificationMethods": "verifyIsElementPresent,verifyElementValue",
        "waitAction": {
          "type": "wait_for_visible",
          "timeout": 10000,
          "state": "visible"
        }
      },
      {
        "elementName": "patient_link",
        "elementType": "Link",
        "locatorIdentifierType": "role",
        "locatorIdentifierValue": "link[name='${patient_name}']",
        "elementActionMethods": "click,getText",
        "elementVerificationMethods": "verifyIsElementPresent,verifyElementText",
        "locatorChain": "first",
        "waitAction": {
          "type": "wait_for_visible",
          "timeout": 30000,
          "state": "visible"
        },
        "isDynamic": true,
        "dynamicParameter": "patient_name"
      }
    ]
  }
]
```

**Generated POM Method:**
```python
def click_link_patient_link(self, patient_name):
    # Wait for element to be visible
    self.do.wait_for_visible(self.link_patient_link_dynamic.format(patient_name), timeout=30000)
    # Using first locator chaining
    self.do.click_first(self.link_patient_link_dynamic.format(patient_name))
    return self
```

**Step Definition Usage (✅ JSON-Driven Approach):**
```python
@when('the user searches for patient "{patient_name}" and clicks the first result')
def search_and_select_patient(page, patient_search_page, patient_name, logger):
    logger.info(f"Searching for patient: {patient_name}")
    patient_search_page.input_text_tb_search_input(patient_name)
    page.keyboard.press("Enter")
    # Wait and click handled automatically by waitAction and locatorChain in JSON
    # NO hardcoded locators - uses class variable: self.link_patient_link_dynamic.format(patient_name)
    patient_search_page.click_link_patient_link_dynamic(patient_name)
    logger.info(f"Clicked patient link: {patient_name}")
```

**❌ WRONG - Hardcoded Approach (DO NOT USE):**
```python
# ❌ NEVER do this - hardcoded locators break JSON-driven pattern
page.get_by_role("link", name=patient_name).first.wait_for(state="visible", timeout=30000)
page.get_by_role("link", name=patient_name).first.click()
```

### Example 2: Wait for Loading Spinner to Disappear

**Scenario:** Click a button and wait for a loading spinner to disappear before proceeding.

**Page JSON:**
```json
{
  "elementName": "submit_button",
  "elementType": "Button",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "button[name='Submit']",
  "elementActionMethods": "click",
  "elementVerificationMethods": "verifyIsElementPresent",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 10000,
    "state": "visible"
  }
},
{
  "elementName": "loading_spinner",
  "elementType": "Div",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "[data-test='loading-indicator']",
  "elementActionMethods": "getText",
  "elementVerificationMethods": "verifyIsElementPresent",
  "waitAction": {
    "type": "wait_for_hidden",
    "timeout": 20000,
    "state": "hidden"
  }
}
```

**Generated POM Methods:**
```python
def click_btn_submit_button(self):
    # Wait for element to be visible
    self.do.wait_for_visible(self.btn_submit_button, timeout=10000)
    self.do.click(self.btn_submit_button)
    return self

def get_text_div_loading_spinner(self):
    # Wait for element to be hidden
    self.do.wait_for_hidden(self.div_loading_spinner, timeout=20000)
    return self.do.get_text(self.div_loading_spinner)
```

**Step Definition Usage:**
```python
@when('the user submits the form')
def submit_form(page, form_page, logger):
    logger.info("Clicking submit button")
    form_page.click_btn_submit_button()
    logger.info("Waiting for loading spinner to disappear")
    form_page.get_text_div_loading_spinner()  # This waits for spinner to hide
    logger.info("Form submitted successfully")
```

### Example 3: Multiple Buttons with Same Text (Strict Mode Violation)

**Scenario:** Multiple "More Tabs" buttons exist on the page, need to click the first one.

**Page JSON:**
```json
{
  "elementName": "more_tabs_button",
  "elementType": "Button",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "button[name='More Tabs']",
  "elementActionMethods": "click,getText,getAttribute",
  "elementVerificationMethods": "verifyIsElementPresent,verifyElementText",
  "locatorChain": "first",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 10000,
    "state": "visible"
  }
}
```

**Generated POM Method:**
```python
def click_btn_more_tabs_button(self):
    # Wait for element to be visible
    self.do.wait_for_visible(self.btn_more_tabs_button, timeout=10000)
    # Using first locator chaining
    self.do.click_first(self.btn_more_tabs_button)
    return self
```

**Step Definition Usage:**
```python
@when('the user clicks the More Tabs button')
def click_more_tabs(page, patient_detail_page, logger):
    logger.info("Clicking More Tabs button")
    patient_detail_page.click_btn_more_tabs_button()
    # Wait for menu to appear
    page.get_by_role("menuitem", name="Care Plan").first.wait_for(state="visible", timeout=20000)
    logger.info("More Tabs menu opened")
```

### Example 4: Dynamic Table Row Selection

**Scenario:** Select a row in a table based on dynamic content (e.g., account ID).

**Page JSON:**
```json
{
  "elementName": "account_row",
  "elementType": "Div",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "[data-account-id='${account_id}']",
  "elementActionMethods": "click,getText",
  "elementVerificationMethods": "verifyIsElementPresent",
  "locatorChain": "first",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  },
  "isDynamic": true,
  "dynamicParameter": "account_id"
}
```

**Generated POM Method:**
```python
def click_div_account_row(self, account_id):
    # Wait for element to be visible
    self.do.wait_for_visible(self.div_account_row_dynamic.format(account_id), timeout=30000)
    # Using first locator chaining
    self.do.click_first(self.div_account_row_dynamic.format(account_id))
    return self
```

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

12. **Run Tests** (CRITICAL - run from `src` directory)
    ```bash
    # Windows - Run all tests in project
    cd src
    python -m pytest projects\<project_name>\tests\ -v

    # Windows - Run specific test file
    python -m pytest projects\<project_name>\tests\step_defs\test_<feature>_steps.py -v

    # Windows - Run specific scenario by keyword
    python -m pytest projects\<project_name>\tests\ -v -k "scenario_name"

    # Linux/Mac - Run all tests in project
    cd src
    python -m pytest projects/<project_name>/tests/ -v

    # Linux/Mac - Run specific test file
    python -m pytest projects/<project_name>/tests/step_defs/test_<feature>_steps.py -v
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

Create all required directories and files (see `03-project-setup.md` for details).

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

**IMPORTANT**: Tests must be run from the `src` directory to ensure the `collab` module is found:

```bash
# Windows - Run all tests in project
cd src
python -m pytest projects\saucedemo\tests\ -v

# Windows - Run specific test file only
python -m pytest projects\saucedemo\tests\step_defs\test_checkout_steps.py -v

# Windows - Run specific scenario by keyword
python -m pytest projects\saucedemo\tests\ -v -k "Complete checkout"

# Windows - Run tests matching a pattern
python -m pytest projects\saucedemo\tests\ -v -k "login or checkout"

# Linux/Mac - Run all tests in project
cd src
python -m pytest projects/saucedemo/tests/ -v

# Linux/Mac - Run specific test file only
python -m pytest projects/saucedemo/tests/step_defs/test_checkout_steps.py -v
```

**Additional pytest options:**
- `-v` : Verbose output showing test names
- `-k "keyword"` : Run only tests matching keyword expression
- `--tb=short` : Shorter traceback on failures
- `-x` : Stop on first failure
- `--headed` : Run with browser visible (if configured)

**Why this is required:**
- The `collab` framework module is located in `src/collab/`
- Running from `src` ensures Python can import `collab.*` modules
- The `tests/conftest.py` sets the working directory to the project folder for config loading
