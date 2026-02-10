---
applyTo: src/projects/**/features/**/*.feature, src/projects/**/tests/**/*_steps.py
---

# BDD Generation

## ⚠️ NO ARTIFACT COPYING (CRITICAL)

**NEVER copy feature files or step definitions from other projects.**

| ❌ FORBIDDEN | ✅ REQUIRED |
|--------------|-------------|
| Copy feature file from other project | Write from user's scenario |
| Copy step definitions | Generate using THIS project's Page Objects |
| Reuse steps from similar scenario | Create fresh steps calling THIS project's POMs |

---

## ⚠️ NO HARDCODED LOCATORS (ENFORCED)
Step definitions **MUST NOT** contain any locators. Validation will **FAIL** if detected.

```python
# ❌ FORBIDDEN - validator will reject
page.locator("#btn").click()
page.get_by_role("button").click()
page.fill("#username", "value")

# ✅ REQUIRED - use Page Object methods only
login_page.click_btn_submit()
login_page.input_text_tb_username("value")
```

All locators must be in **Page JSON** files, accessed via **Page Object** methods.

## Feature File Location
`<PROJECT_PATH>/features/<feature_name>.feature`

## Feature Format
```gherkin
Feature: <Feature Name>
  As a <role>
  I want <goal>
  So that <benefit>

  Background:
    Given the application is running

  Scenario: <Scenario Name>
    Given <precondition>
    When <action>
    Then <verification>
```

## Run POM Generator
```bash
cd <PROJECT_PATH>
python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
```

## Step Definition Template
```python
import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from collab.core.utils.logger_factory import LoggerFactory
from projects.<project>.pageobjects.pw_pages.<PageName> import <PageName>

scenarios('../../features/<feature>.feature')
logger = LoggerFactory.get_logger("BDD_TEST")

@pytest.fixture
def <page>_page(page):
    return <PageName>(page)

@given('the user is on the page')
def navigate(page, base_page, <page>_page, prop, logger):
    base_url = prop.environment.get("urls", "test.baseURI1.homepage")
    base_page.open_url(base_url)
    assert <page>_page.is_present_<element>()

@when(parsers.parse('the user enters "{value}" in the field'))
def enter_value(<page>_page, value, logger):
    <page>_page.input_text_tb_<field>(value)

@when('the user clicks the button')
def click_button(<page>_page, logger):
    <page>_page.click_btn_<button>()

@then('the user should see the element')
def verify_element(<page>_page, logger):
    assert <page>_page.is_present_<element>()
```

## Method Naming Convention

### Generated Method Pattern
```
<action>_<prefix>_<elementName>[_dynamic](parameters)
```

### Element Type Prefixes
| Type | Prefix | Example Method |
|------|--------|----------------|
| TextBox | tb_ | `input_text_tb_username_field(text)` |
| Button | btn_ | `click_btn_login_button()` |
| Link | link_ | `click_link_home_nav_item()` |
| ComboBox | cmb_ | `click_cmb_status_combobox()` |
| Tab | tab_ | `click_tab_details_tab()` |
| RadioButton | rbtn_ | `click_rbtn_person_account_radio()` |
| Option | opt_ | `click_opt_status_option_dynamic(value)` |
| Dialog | dlg_ | `get_text_dlg_modal_dialog()` |

### Dynamic Elements
For elements with `isDynamic: true`:
```python
# Page JSON elementName: "record_link" with isDynamic: true
page.click_link_record_link_dynamic("John Doe")

# Page JSON elementName: "record_link_dynamic" with isDynamic: true
# WARNING: Double _dynamic suffix!
page.click_link_record_link_dynamic_dynamic("John Doe")
```

**⚠️ Always check the actual generated Page Object to confirm method names**

## Run Tests

### PowerShell (Windows)
```powershell
$env:PYTHONPATH = "<FRAMEWORK_SRC_PATH>"; pytest <PROJECT_PATH>/tests/step_defs/<test_file>.py -v --tb=short
```

### Example
```powershell
$env:PYTHONPATH = "c:\Users\PawanKumarSingh\demo\hcsc_simplified\src"; pytest tests/step_defs/test_login_steps.py -v --tb=short
```

### Bash (Linux/Mac)
```bash
PYTHONPATH=<FRAMEWORK_SRC_PATH> pytest <PROJECT_PATH>/tests/step_defs/<test_file>.py -v --tb=short
```

### Run All Tests in Project
```powershell
$env:PYTHONPATH = "<FRAMEWORK_SRC_PATH>"; pytest <PROJECT_PATH>/tests/ -v --tb=short
```

## Custom Methods Preservation
```python
# ===== CUSTOM METHODS START - DO NOT REMOVE THIS LINE =====
def custom_composite_method(self, param):
    self.input_text_tb_field(param)
    self.click_btn_button()
    return self
# ===== CUSTOM METHODS END - DO NOT REMOVE THIS LINE =====
```
