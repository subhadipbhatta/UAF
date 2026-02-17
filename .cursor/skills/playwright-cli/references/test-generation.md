# Test Generation

Generate Python pytest test code and Page JSON artifacts as you interact with the browser using `playwright-cli`.

## How It Works

1. Browse the live app with `playwright-cli` commands — each action returns a page snapshot.
2. Use the snapshot output to identify elements (refs, roles, attributes) and build **Page JSON** files with XPath locators.
3. Run the POM generator to produce Python page object classes from the Page JSONs.
4. Compose **pure pytest** test methods that use the generated POM classes.

## Example Workflow

```bash
# Start a session and navigate to the login page
playwright-cli open https://example.com/login

# Take a snapshot to see elements
playwright-cli snapshot
# Output shows: e1 [textbox "Email"], e2 [textbox "Password"], e3 [button "Sign In"]

# Fill form fields while discovering locators
playwright-cli fill e1 "user@example.com"
playwright-cli fill e2 "password123"
playwright-cli click e3

# Snapshot the next page to capture new elements
playwright-cli snapshot
# Output shows: e10 [heading "Welcome back"], e11 [link "Dashboard"], ...
```

## Step 1: Create Page JSON from Snapshot

After each snapshot, create a Page JSON file with the discovered locators:

```json
{
  "pageName": "LoginPage",
  "operation": "read_write",
  "parentClassName": "NA",
  "childClassNames": "NA",
  "locators": [
    {
      "elementName": "username",
      "elementType": "TextBox",
      "locatorIdentifierType": "xpath",
      "locatorIdentifierValue": "//input[@data-test='username']",
      "elementActionMethods": "setText,getValue",
      "elementVerificationMethods": "verifyIsElementPresent"
    },
    {
      "elementName": "password",
      "elementType": "TextBox",
      "locatorIdentifierType": "xpath",
      "locatorIdentifierValue": "//input[@data-test='password']",
      "elementActionMethods": "setText,getValue",
      "elementVerificationMethods": "verifyIsElementPresent"
    },
    {
      "elementName": "login",
      "elementType": "Button",
      "locatorIdentifierType": "xpath",
      "locatorIdentifierValue": "//input[@data-test='login-button']",
      "elementActionMethods": "click",
      "elementVerificationMethods": "verifyIsElementPresent"
    }
  ]
}
```

## Step 2: Validate & Generate POM Classes

```powershell
cd src\projects\<your_project>
# Validate Page JSONs
$env:PYTHONPATH = "<FRAMEWORK_SRC_PATH>"; python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py validate
# Generate POM classes
$env:PYTHONPATH = "<FRAMEWORK_SRC_PATH>"; python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
```

This produces POM classes in `pageobjects/pw_pages/` with methods like:
- `input_text_tb_username(text)` — type into the username TextBox
- `input_text_tb_password(text)` — type into the password TextBox
- `click_btn_login()` — click the login Button
- `is_present_btn_login()` — verify the login Button is present

## Step 3: Build a Pytest Test File

Compose a pure pytest test class using the generated POM methods:

```python
import pytest
from collab.core.utils.logger_factory import LoggerFactory
from projects.<project>.pageobjects.pw_pages.LoginPage import LoginPage
from projects.<project>.pageobjects.pw_pages.DashboardPage import DashboardPage

logger = LoggerFactory.get_logger("TEST")


class TestLogin:

    def test_successful_login(self, page, prop):
        logger.info("Step: Navigate to login page")
        base_url = prop.environment.get("urls", "test.baseURI1.<app>.home")
        page.goto(base_url)
        page.wait_for_load_state('domcontentloaded')

        login = LoginPage(page)
        logger.info("Step: Enter credentials")
        login.input_text_tb_username("standard_user")
        login.input_text_tb_password("secret_sauce")
        login.click_btn_login()
        page.wait_for_load_state('domcontentloaded')

        dashboard = DashboardPage(page)
        logger.info("Step: Verify dashboard loaded")
        assert dashboard.is_present_lb_welcome_message(), "Dashboard did not load"
```

## Best Practices

### 1. Always Snapshot Before Creating Page JSONs

Take a snapshot of the live page to discover stable attributes (`data-test`, `id`, `name`, `aria-label`). Never guess locators.

```bash
playwright-cli open https://example.com
playwright-cli snapshot
# Review the element structure — identify data-test attributes, IDs, names
```

### 2. Use XPath Locators in Page JSONs

Follow the framework's locator strategy. Prefer attributes in this order:
1. `data-test` / `data-testid`
2. `id`
3. `name`
4. `aria-label` / role
5. Structural XPath (last resort)

```json
{
  "elementName": "submit",
  "elementType": "Button",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//button[@data-test='submit-btn']",
  "elementActionMethods": "click",
  "elementVerificationMethods": "verifyIsElementPresent"
}
```

### 3. Add Assertions Using POM `is_present_*` Methods

Generated POM classes include verification methods. Use them in assertions:

```python
# Verify element is present
assert login.is_present_btn_login(), "Login button not found"

# Verify text content
assert "Welcome" in dashboard.get_text_lb_welcome_message(), "Welcome message missing"
```

### 4. One Test File Per Functional Area

Group related scenarios in the same test file and class. Different functional areas go into separate files:

```
tests/
  test_login.py       # TestLogin — all authentication scenarios
  test_checkout.py    # TestCheckout — all checkout flow scenarios
  test_cart.py        # TestCart — all cart operation scenarios
```

### 5. Log Every Major Step

Use the framework logger for traceability:

```python
logger.info("Step: Navigate to product page")
logger.info("Step: Add item to cart")
logger.info("Step: Verify cart count updated")
```
