---
applyTo: src/projects/**/tests/**/*_steps.py
exclude: src/projects/salesforce*/**
---

# Web Step Definitions

## JSON-Driven Approach (REQUIRED)

### ✅ CORRECT - Use Page Object Methods
```python
@when('the user searches for "{term}"')
def search(page, search_page, term, logger):
    search_page.input_text_tb_search_field(term)
    page.keyboard.press("Enter")
    search_page.click_link_result_dynamic(term)  # Wait handled by JSON
```

### ❌ WRONG - Hardcoded Locators
```python
# NEVER DO THIS
page.get_by_role("link", name=term).first.click()
page.locator("[data-test='search']").fill(term)
```

## Step Definition Patterns

### Navigation
```python
@given('the user is on the login page')
def navigate(page, base_page, login_page, prop, logger):
    base_url = prop.environment.get("urls", "test.baseURI1.homepage")
    base_page.open_url(base_url)
    assert login_page.is_present_tb_username_field()
```

### Form Input
```python
@when(parsers.parse('the user enters "{value}" in username'))
def enter_username(login_page, value, logger):
    login_page.input_text_tb_username_field(value)
```

### Button Click
```python
@when('the user clicks login')
def click_login(login_page, logger):
    login_page.click_btn_login_button()
```

### Verification
```python
@then('the user should see the dashboard')
def verify_dashboard(dashboard_page, logger):
    assert dashboard_page.is_present_lb_welcome_message()
```

### Dynamic Element
```python
@when('the user clicks product "{product_name}"')
def click_product(inventory_page, product_name, logger):
    inventory_page.click_link_product_dynamic(product_name)
```

## Complete Example
```python
import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from collab.core.utils.logger_factory import LoggerFactory
from projects.web_project.pageobjects.pw_pages.LoginPage import LoginPage
from projects.web_project.pageobjects.pw_pages.DashboardPage import DashboardPage

scenarios('../../features/login.feature')
logger = LoggerFactory.get_logger("BDD_TEST")

@pytest.fixture
def login_page(page):
    return LoginPage(page)

@pytest.fixture
def dashboard_page(page):
    return DashboardPage(page)

@given('the user is on the login page')
def on_login_page(page, base_page, login_page, prop):
    base_page.open_url(prop.environment.get("urls", "test.baseURI1.homepage"))
    assert login_page.is_present_tb_username_field()

@when(parsers.parse('the user logs in as "{username}" with "{password}"'))
def login(login_page, username, password, logger):
    logger.info(f"Logging in as {username}")
    login_page.input_text_tb_username_field(username)
    login_page.input_text_tb_password_field(password)
    login_page.click_btn_login_button()

@then('the user should see the dashboard')
def verify_dashboard(dashboard_page, logger):
    assert dashboard_page.is_present_lb_dashboard_heading()
    logger.info("Dashboard verified")
```
