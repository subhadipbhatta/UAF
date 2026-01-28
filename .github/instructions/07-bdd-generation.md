# BDD Feature File and Step Definitions Generation

## Generate Feature File

**Location**: `<PROJECT_PATH>/features/<feature_name>.feature`

### Scenario Count Rules

- **If user specifies `Scenario: single`**: Generate ONLY ONE scenario that covers the main user flow
- **If user specifies `Scenario: multiple`** (or default): Generate multiple scenarios including edge cases, parameterized tests, and validation scenarios

### Use MCP Tools for Feature Generation

```
# Tool: activate_bdd_scenario_tools
# Tool: mcp_webgen_parse_user_story (if user provides raw story)
# Tool: mcp_webgen_build_scenario
# Tool: activate_feature_file_management  
# Tool: mcp_webgen_generate_feature_file
```

### Feature File Format - Single Scenario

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

### Feature File Format - Multiple Scenarios (Default)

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

## Run POM Generator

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

## Generate Step Definitions

**Location**: `<PROJECT_PATH>/tests/step_defs/test_<feature_name>_steps.py`

### ⚠️ CRITICAL: Always Use JSON-Driven Page Object Methods

**NEVER use hardcoded Playwright locators in step definitions.** Always use page object methods generated from JSON files.

**❌ WRONG - Hardcoded Locators:**
```python
@when('the user searches for patient "{patient_name}"')
def search_for_patient(page, patient_name, logger):
    page.get_by_role("link", name=patient_name).first.wait_for(state="visible", timeout=30000)
    page.get_by_role("link", name=patient_name).first.click()
```

**✅ CORRECT - JSON-Driven Page Object Methods:**
```python
@when('the user searches for patient "{patient_name}"')
def search_for_patient(page, accounts_list_page, patient_name, logger):
    # Wait and click handled by waitAction and locatorChain in JSON
    accounts_list_page.click_link_patient_link_dynamic(patient_name)
```

### Benefits of JSON-Driven Approach

1. **Single Source of Truth**: Locators defined once in JSON, used everywhere
2. **Automatic Wait Actions**: Wait actions configured in JSON are automatically applied
3. **Locator Chaining**: Chaining (`.first`, `.nth`) handled in JSON, not hardcoded
4. **Easy Maintenance**: Update JSON → Regenerate POM → All tests benefit
5. **Consistency**: Same locator used across all actions and verifications

### Use MCP Tool or Generate Manually

```
# Tool: mcp_webgen_generate_step_definitions
Feature File: <feature_name>.feature
Project Path: <PROJECT_PATH>
Save To File: true
```

### Step Definition Template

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
    # ⚠️ NEVER use networkidle - Salesforce has continuous background network activity
    # ✅ Use element-based wait configured in page JSON (waitAction)
    # Verify page loaded using page object - waitAction handled automatically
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
    # Wait handled automatically by waitAction in JSON - NO networkidle needed
    <page_name>_page.click_btn_<button_name>()
    # If navigation occurs, wait for next page element using page object method
    # Example: next_page.is_present_lb_page_heading()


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
