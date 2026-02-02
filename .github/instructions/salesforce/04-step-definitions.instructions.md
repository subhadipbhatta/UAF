---
applyTo: src/projects/salesforce*/**/tests/**/*_steps.py
---

# Salesforce Step Definitions

## Key Rules
1. NEVER use `networkidle`
2. ALWAYS use page object methods
3. Wait actions handled by JSON
4. Use dynamic parameters for variable data
5. Use `user_data_dir` for MFA bypass (recommended)

## MFA/OTP Handling

### Option 1: Persistent Browser Profile (RECOMMENDED)
Use `user_data_dir` to persist session and bypass MFA after first login:

**Setup in qa.ini:**
```ini
[browser]
user_data_dir = ./browser_profile
```

**Step definition (no OTP wait needed):**
```python
@when('the user logs into Salesforce')
def login_salesforce(page, login_page, home_page, prop, logger):
    # Session persisted - MFA bypassed after first run
    login_page.input_text_tb_username(prop.environment.get("credentials", "test.username"))
    login_page.input_text_tb_password(prop.environment.get("credentials", "test.password"))
    login_page.click_btn_login()
    
    # No long wait needed - session is persistent
    home_page.is_present_btn_app_launcher()
    logger.info("Login successful")
```

**First run:** Complete MFA manually, session saved to `browser_profile/`
**Subsequent runs:** Session reused, MFA skipped automatically

### Option 2: OTP Wait (Fallback)
If persistent profile not configured, wait for manual OTP entry:
```python
@when('the user logs into Salesforce')
def login_salesforce(page, login_page, home_page, prop, logger):
    login_page.input_text_tb_username(prop.environment.get("credentials", "test.username"))
    login_page.input_text_tb_password(prop.environment.get("credentials", "test.password"))
    login_page.click_btn_login()
    
    # Wait for manual OTP if required
    logger.info("Waiting 50s for OTP entry if required...")
    page.wait_for_timeout(50000)
    
    # Verify login using page object (waitAction in JSON)
    home_page.is_present_btn_app_launcher()
    logger.info("Login successful")
```

## Navigation
```python
@given('the user is on the Accounts page')
def navigate_accounts(page, base_page, accounts_page, prop, logger):
    base_page.open_url(prop.environment.get("urls", "test.baseURI1.homepage"))
    # Wait handled by JSON waitAction
    accounts_page.is_present_lb_accounts_heading()
```

## Search and Select
```python
@when('the user searches for patient "{patient_name}"')
def search_patient(page, accounts_page, patient_name, logger):
    accounts_page.input_text_tb_search_field(patient_name)
    page.keyboard.press("Enter")
    # Wait and click handled by JSON (waitAction + locatorChain)
    accounts_page.click_link_patient_link_dynamic(patient_name)
    logger.info(f"Selected patient: {patient_name}")
```

## Tab Navigation
```python
@when('the user opens Care Plan tab')
def open_care_plan(patient_detail_page, logger):
    patient_detail_page.click_btn_more_tabs_button()
    # Menu item wait handled by JSON
    patient_detail_page.click_btn_care_plan_menu_item()
```

## Create Record
```python
@when('the user creates a new care plan "{plan_name}"')
def create_care_plan(care_plan_page, plan_name, logger):
    care_plan_page.click_btn_new_button()
    # Modal wait handled by JSON
    care_plan_page.input_text_tb_care_plan_name(plan_name)
    care_plan_page.click_btn_save_button()
    logger.info(f"Created care plan: {plan_name}")
```

## Related List Action
```python
@when('the user clicks New in "{list_name}" related list')
def click_related_new(detail_page, list_name, logger):
    # Dynamic locator with sibling approach
    detail_page.click_btn_related_list_new_dynamic(list_name)
```

## Verification
```python
@then('the user should see patient "{patient_name}" details')
def verify_patient(patient_detail_page, patient_name, logger):
    # Wait handled by JSON
    assert patient_detail_page.is_present_lb_patient_name_dynamic(patient_name)
    logger.info(f"Patient details verified: {patient_name}")
```

## Complete Example
```python
import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from collab.core.utils.logger_factory import LoggerFactory
from projects.salesforce.pageobjects.pw_pages.LoginPage import LoginPage
from projects.salesforce.pageobjects.pw_pages.HomeDashboardPage import HomeDashboardPage
from projects.salesforce.pageobjects.pw_pages.AccountsListPage import AccountsListPage
from projects.salesforce.pageobjects.pw_pages.PatientDetailPage import PatientDetailPage

scenarios('../../features/salesforce_flow.feature')
logger = LoggerFactory.get_logger("SF_BDD")

@pytest.fixture
def login_page(page):
    return LoginPage(page)

@pytest.fixture
def home_page(page):
    return HomeDashboardPage(page)

@pytest.fixture
def accounts_page(page):
    return AccountsListPage(page)

@pytest.fixture
def patient_page(page):
    return PatientDetailPage(page)

@given('the user is logged into Salesforce')
def logged_in(page, base_page, login_page, home_page, prop):
    base_page.open_url(prop.environment.get("urls", "test.baseURI1.homepage"))
    login_page.input_text_tb_username(prop.environment.get("credentials", "test.username"))
    login_page.input_text_tb_password(prop.environment.get("credentials", "test.password"))
    login_page.click_btn_login()
    page.wait_for_timeout(50000)  # OTP wait
    home_page.is_present_btn_app_launcher()

@when('the user navigates to Accounts')
def go_accounts(home_page, accounts_page):
    home_page.click_link_accounts_tab()
    accounts_page.is_present_lb_accounts_heading()

@when(parsers.parse('the user searches for "{name}"'))
def search(page, accounts_page, name):
    accounts_page.input_text_tb_search_field(name)
    page.keyboard.press("Enter")
    accounts_page.click_link_patient_link_dynamic(name)

@then(parsers.parse('the patient "{name}" details are displayed'))
def verify(patient_page, name):
    assert patient_page.is_present_lb_patient_heading_dynamic(name)
```
