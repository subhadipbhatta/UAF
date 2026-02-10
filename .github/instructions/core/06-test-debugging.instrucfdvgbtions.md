---
applyTo: src/projects/**/tests/**, src/projects/**/pagejsons_playwright/**, src/projects/**/pageobjects/**
---

# Test Debugging

## ⚠️ Test Execution is MANDATORY
Tests MUST be run after generating all artifacts. The workflow is:
```
Generate Artifacts → Validate → Fix Validation Errors → Run Tests → Fix Test Failures → Re-run → Repeat until Pass
```

**Never skip test execution** - validation alone does not guarantee working tests.

## Pre-Debug: Validate First
Before debugging test failures, run validation to catch common issues:
```python
from collab.ui.utils.project_scaffold import validate_project

result = validate_project("src/projects/my_project")
if not result.is_valid:
    print("Fix these errors first:")
    for error in result.errors:
        print(f"  - {error}")
```

---

## Validation Error Handling

### Validation Error Categories

| Category | Prefix | Description |
|----------|--------|-------------|
| `directory` | Directory structure | Missing required folders |
| `file_not_found` | Missing files | Required files not created |
| `page_json` | Page JSON content | Invalid element types, methods |
| `page_json_schema` | Page JSON structure | Missing required keys |
| `python_syntax` | Python file errors | Syntax errors in generated code |
| `feature_syntax` | Feature file errors | Invalid Gherkin format |
| `method_ref` | Method references | Step defs calling non-existent methods |
| `hardcoded_locator` | Forbidden locators | **Locators in step definitions (NEVER ALLOWED)** |
| `ini_syntax` | Config files | pytest.ini/setup.cfg errors |

### Fix: Directory Structure Errors
**Error:** `directory: Missing required directory: pageobjects`

**Fix:** Re-run scaffold or create manually:
```python
from collab.ui.utils.project_scaffold import ProjectScaffold

scaffold = ProjectScaffold()
scaffold.create_project("my_project", "https://example.com")
```

### Fix: Page JSON Schema Errors
**Error:** `page_json_schema: Missing required key: pageName`

**Fix:** Add the missing key to the Page JSON:
```json
[{
  "pageName": "LoginPage",  // ← Add missing key
  "operation": "create",
  "parentClassName": "NA",
  "childClassNames": "NA",
  "locators": [...]
}]
```

### Fix: Page JSON Content Errors
**Error:** `page_json: Invalid elementType 'Buton' for element 'submit_button'`

**Fix:** Correct the elementType in Page JSON:
```json
{
  "elementName": "submit_button",
  "elementType": "Button",  // ← Fix typo: "Buton" → "Button"
  ...
}
```

**Valid Element Types:**
```
TextBox, Button, Link, DropDown, CheckBox, RadioButton, ComboBox, 
ListBox, Option, MenuItem, Menu, Tab, TabPanel, Dialog, Grid, 
GridCell, Tree, TreeItem, Slider, Spinner, Alert, Tooltip, 
Label, Div, TextArea, Image, Iframe
```

### Fix: Invalid Action Method Errors
**Error:** `page_json: Invalid action method 'clickButton' for elementType 'Button'`

**Fix:** Use valid action methods for the element type:
```json
{
  "elementType": "Button",
  "elementActionMethods": "click,doubleClick,getText",  // ← Valid methods
  ...
}
```

→ **See:** `04-page-json-format.md` for valid methods per element type

### Fix: Method Reference Errors
**Error:** `method_ref: Method 'click_btn_login_button' called on 'LoginPage' not found. Available: click_btn_login_btn`

**Cause:** Step definition calls a method that doesn't exist in the generated Page Object.

**Fix Options:**

1. **Update Page JSON element name** (if naming was wrong):
```json
{
  "elementName": "login_btn",  // Change to match expected
  ...
}
```
Then regenerate POM:
```bash
cd <PROJECT_PATH>
python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
```

2. **Update step definition** (if Page Object is correct):
```python
# Wrong:
login_page.click_btn_login_button()

# Correct (match the generated method name):
login_page.click_btn_login_btn()
```

### Fix: Dynamic Element Method Errors
**Error:** `method_ref: Method 'click_link_account_link_dynamic' not found. Available: click_link_account_link_dynamic_dynamic`

**Cause:** When `isDynamic: true` AND `elementName` contains `_dynamic`, POM generator adds another `_dynamic` suffix.

**Fix Options:**

1. **Remove `_dynamic` from elementName** (recommended):
```json
{
  "elementName": "account_link",  // ← Remove _dynamic
  "isDynamic": true,
  ...
}
```
Regenerate POM → Method becomes: `click_link_account_link_dynamic(param)`

2. **Update step definition** to use double suffix:
```python
# Use the actual generated method name:
page.click_link_account_link_dynamic_dynamic("John Doe")
```

### Fix: Hardcoded Locator Errors (CRITICAL)
**Error:** `hardcoded_locator: Line 45: Hardcoded locator detected (page.locator() with CSS selector)`

**This is a CRITICAL violation. Locators MUST NEVER be in step definitions.**

**Forbidden patterns:**
```python
# ❌ NEVER DO THIS in step definitions
page.locator("#login-btn").click()
page.get_by_role("button", name="Submit").click()
page.query_selector(".slds-button").click()
element = page.locator("//button[@type='submit']")
page.fill("#username", "user@example.com")
```

**Fix:** Move locator to Page JSON and use Page Object method:

1. **Add element to Page JSON:**
```json
{
  "elementName": "login_button",
  "elementType": "Button",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "#login-btn",
  "elementActionMethods": "click"
}
```

2. **Regenerate POM:**
```bash
python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
```

3. **Use Page Object method in step definition:**
```python
# ✅ CORRECT - use Page Object method
login_page.click_btn_login_button()
```

**Allowed in step definitions:**
```python
# ✅ These are OK
page.keyboard.press("Enter")
page.wait_for_timeout(5000)
base_page.open_url(url)
login_page.click_btn_submit()  # Page Object method
assert login_page.is_present_lb_heading()
```

### Fix: Python Syntax Errors
**Error:** `python_syntax: SyntaxError in LoginPage.py line 45`

**Fix:** 
1. Read the generated file to find the error
2. Check if Page JSON has invalid characters
3. Fix Page JSON and regenerate POM:
```bash
cd <PROJECT_PATH>
python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
```

### Fix: Feature File Syntax Errors
**Error:** `feature_syntax: Line 15: Expected step keyword (Given/When/Then/And/But)`

**Fix:** Correct the Gherkin syntax:
```gherkin
# Wrong:
Scenario: Login test
  Navigate to login page  # ← Missing keyword

# Correct:
Scenario: Login test
  Given the user navigates to login page
```

---

## Validation Error Fix Loop

```
┌─────────────────────────────────────────┐
│  1. Run Validation                      │
│     validate_project(project_path)      │
└─────────────┬───────────────────────────┘
              │
              ▼
        ┌───────────┐
        │ PASSED?   │──Yes──▶ Continue to Tests ✅
        └─────┬─────┘
              │ No
              ▼
┌─────────────────────────────────────────┐
│  2. Analyze Errors                      │
│     - Read error category               │
│     - Identify source file              │
│     - Determine fix action              │
└─────────────┬───────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────┐
│  3. Fix Source File                     │
│     - Page JSON: Fix content/schema     │
│     - Step Def: Fix method calls        │
│     - Feature: Fix Gherkin syntax       │
└─────────────┬───────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────┐
│  4. Regenerate (if Page JSON changed)   │
│     auto_pom_generator_playwright.py    │
└─────────────┬───────────────────────────┘
              │
              ▼
        (Go to Step 1)
```

---

## Error → Fix Mapping
| Error | Fix |
|-------|-----|
| strict mode violation | Add `"locatorChain": "first"` |
| Timeout/not found | Add `waitAction` with timeout |
| networkidle timeout | Replace with element `waitAction` |
| Dynamic parameter issues | Verify `isDynamic` and `dynamicParameter` |
| Unsubstituted ${VAR} | Re-run scaffold or fix template vars |
| Missing page JSON keys | Add required keys (pageName, locators, etc.) |
| Python syntax error | Check generated files for errors |

## Fix: Strict Mode Violation
```json
{
  "elementName": "button",
  "locatorChain": "first"
}
```

## Fix: Element Not Found
```json
{
  "elementName": "element",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  }
}
```

## Fix: Dynamic Locator
```json
{
  "elementName": "dynamic_link",
  "locatorIdentifierValue": "link[name='${param}']",
  "isDynamic": true,
  "dynamicParameter": "param",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 30000}
}
```

## Timeout Guidelines
| Element Type | Timeout |
|--------------|---------|
| Static | 10000ms |
| AJAX-loaded | 30000ms |
| Heavy data | 45000-60000ms |
| Loading spinners | 15000-20000ms |

## After Fix

### 1. Validate the fix
```python
from collab.ui.utils.project_scaffold import validate_file

# Validate the fixed file
result = validate_file("path/to/fixed_page.json")
assert result.is_valid, result.errors
```

### 2. Regenerate POM
```bash
cd <PROJECT_PATH>
python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
```

### 3. Final validation
```python
from collab.ui.utils.project_scaffold import validate_project

result = validate_project("src/projects/my_project")
assert result.is_valid, f"Validation failed: {result.errors}"
```

### 4. Run tests

**PowerShell (Windows):**
```powershell
$env:PYTHONPATH = "<FRAMEWORK_SRC_PATH>"; pytest <PROJECT_PATH>/tests/step_defs/<test_file>.py -v --tb=short
```

**Example:**
```powershell
$env:PYTHONPATH = "c:\Users\PawanKumarSingh\demo\hcsc_simplified\src"; pytest tests/step_defs/test_appointment_management_steps.py -v --tb=short
```

## Validation CLI
```bash
# Validate entire project
python -m collab.ui.utils.project_scaffold.scaffold_manager validate src/projects/my_project

# Exit code 0 = valid, 1 = errors found
```

## Test Execution Loop (MANDATORY)

The agent MUST follow this loop after generating artifacts:

```
┌─────────────────────────────────────┐
│  1. Run Tests                       │
│     pytest ... -v --tb=short        │
└─────────────┬───────────────────────┘
              │
              ▼
        ┌─────────┐
        │ Pass?   │──Yes──▶ DONE ✅
        └────┬────┘
             │ No
             ▼
┌─────────────────────────────────────┐
│  2. Analyze Failure                 │
│     - Read pytest output            │
│     - Identify failing step         │
│     - Categorize error type         │
└─────────────┬───────────────────────┘
              │
              ▼
┌─────────────────────────────────────┐
│  3. Fix Issue                       │
│     - Update page JSON OR           │
│     - Fix step definition OR        │
│     - Add missing element           │
└─────────────┬───────────────────────┘
              │
              ▼
┌─────────────────────────────────────┐
│  4. Regenerate POM (if JSON fixed)  │
│     auto_pom_generator_playwright.py│
└─────────────┬───────────────────────┘
              │
              ▼
        (Go to Step 1)
```

### Blocking Issues
If tests cannot pass due to external factors:
- **MFA/2FA Required**: Note that manual intervention needed
- **Network/Env Issues**: Document and provide workaround
- **Missing Data/Permissions**: List prerequisites
- **Known Bug in SUT**: Document with evidence

Even with blocking issues, the agent MUST attempt to run tests and document the outcome.
