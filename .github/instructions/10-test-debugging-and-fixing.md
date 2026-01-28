# Test Debugging and Fixing Guide

## Overview

This guide provides step-by-step instructions for fixing test failures using framework best practices. When tests fail, use this guide to systematically identify and resolve issues using wait actions, locator chaining, and other framework features.

## Common Test Failure Patterns and Solutions

### Pattern 1: Strict Mode Violation

**Error Message:**
```
playwright._impl._errors.Error: Locator.click: Error: strict mode violation: 
locator("role=button[name='More Tabs']") resolved to 2 elements:
```

**Root Cause:** Multiple elements match the locator, and Playwright requires explicit disambiguation.

**Solution:** Add `locatorChain: "first"` to the element in page JSON.

**Steps:**
1. Identify the failing element from the error message
2. Open the relevant page JSON file: `<PROJECT_PATH>/pagejsons_playwright/<page>_page.json`
3. Find the element definition
4. Add `"locatorChain": "first"` field
5. Regenerate POM: `python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write`
6. Re-run the test

**Example Fix:**

**Before:**
```json
{
  "elementName": "more_tabs_button",
  "elementType": "Button",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "button[name='More Tabs']",
  "elementActionMethods": "click"
}
```

**After:**
```json
{
  "elementName": "more_tabs_button",
  "elementType": "Button",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "button[name='More Tabs']",
  "elementActionMethods": "click",
  "locatorChain": "first"
}
```

**Generated Code Change:**
```python
# Before
def click_btn_more_tabs_button(self):
    self.do.click(self.btn_more_tabs_button)
    return self

# After
def click_btn_more_tabs_button(self):
    self.do.wait_for_visible(self.btn_more_tabs_button, timeout=10000)
    self.do.click_first(self.btn_more_tabs_button)
    return self
```

---

### Pattern 2: Element Not Found / Timeout Error

**Error Message:**
```
playwright._impl._errors.TimeoutError: Timeout 30000ms exceeded.
Locator.wait_for: Timeout exceeded while waiting for element
```

**Root Cause:** Element is not available when the test tries to interact with it, or element takes longer than default timeout to appear.

**Solution:** Add `waitAction` with appropriate timeout to the element in page JSON.

**Steps:**
1. Identify the failing element from the error message or test code
2. Determine if element:
   - Appears after page load (use `wait_for_visible`)
   - Disappears after action (use `wait_for_hidden`)
   - Loads slowly (increase timeout)
3. Open the relevant page JSON file
4. Add `waitAction` field with appropriate type and timeout
5. Regenerate POM
6. Re-run the test

**Example Fix:**

**Before:**
```json
{
  "elementName": "patient_link",
  "elementType": "Link",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "link[name='${patient_name}']",
  "elementActionMethods": "click",
  "isDynamic": true,
  "dynamicParameter": "patient_name"
}
```

**After:**
```json
{
  "elementName": "patient_link",
  "elementType": "Link",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "link[name='${patient_name}']",
  "elementActionMethods": "click",
  "locatorChain": "first",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  },
  "isDynamic": true,
  "dynamicParameter": "patient_name"
}
```

**Generated Code Change:**
```python
# Before
def click_link_patient_link(self, patient_name):
    self.do.click(self.link_patient_link_dynamic.format(patient_name))
    return self

# After
def click_link_patient_link(self, patient_name):
    # Wait for element to be visible
    self.do.wait_for_visible(self.link_patient_link_dynamic.format(patient_name), timeout=30000)
    # Using first locator chaining
    self.do.click_first(self.link_patient_link_dynamic.format(patient_name))
    return self
```

---

### Pattern 3: Network Idle Timeout in SPAs

**Error Message:**
```
playwright._impl._errors.TimeoutError: Timeout 30000ms exceeded.
page.wait_for_load_state('networkidle')
```

**Root Cause:** Single Page Applications (SPAs) like Salesforce Lightning have continuous background network activity, making `networkidle` unreliable.

**Solution:** Replace `networkidle` waits with explicit element waits using `waitAction` in page JSON. Use JSON-driven page object methods instead of hardcoded Playwright calls.

**Steps:**
1. Find step definitions using `page.wait_for_load_state('networkidle')` or hardcoded `page.get_by_role()` calls
2. Identify the element that should appear after navigation
3. Add element to page JSON with `waitAction` if missing
4. Update step definition to use JSON-driven page object method
5. Regenerate POM
6. Re-run the test

**Example Fix:**

**Step Definition Before (❌ WRONG - Hardcoded Locators):**
```python
@when('the user searches for patient "{patient_name}"')
def search_for_patient(page, accounts_list_page, patient_name, logger):
    accounts_list_page.input_text_tb_search_list_field(patient_name)
    page.keyboard.press("Enter")
    page.wait_for_load_state('networkidle', timeout=30000)  # ❌ Unreliable in SPAs
    page.get_by_role("link", name=patient_name).first.wait_for(state="visible", timeout=30000)  # ❌ Hardcoded
    logger.info(f"Searched for patient: {patient_name}")
```

**Page JSON Update:**
```json
{
  "elementName": "patient_link",
  "locatorChain": "first",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  }
}
```

**Step Definition After:**
```python
@when('the user searches for patient "{patient_name}"')
def search_for_patient(page, accounts_list_page, patient_name, logger):
    accounts_list_page.input_text_tb_search_list_field(patient_name)
    page.keyboard.press("Enter")
    # Wait for patient link to appear (handled by waitAction in JSON)
    # Using JSON-driven page object method - waitAction and locatorChain handled automatically
    accounts_list_page.is_present_link_patient_link_dynamic(patient_name)
    logger.info(f"Searched for patient: {patient_name}")
```

**Key Points:**
- ✅ Uses `accounts_list_page.is_present_link_patient_link_dynamic(patient_name)` - JSON-driven method
- ✅ Wait action (`wait_for_visible`) is handled automatically by the generated method
- ✅ Locator chaining (`.first`) is handled automatically by the generated method
- ❌ NO hardcoded `page.get_by_role()` calls
- ❌ NO hardcoded `wait_for()` calls

---

### Pattern 4: Flaky Tests Due to Timing Issues

**Error Message:**
```
Test passes sometimes but fails intermittently with element not found errors
```

**Root Cause:** Race conditions - test interacts with elements before they're ready.

**Solution:** Add `waitAction` to all elements involved in the flaky flow.

**Steps:**
1. Identify the flaky test scenario
2. List all elements involved in the flow
3. Add `waitAction` to each element with appropriate timeout
4. Consider using `wait_for_attached` for elements that may not be immediately visible
5. Regenerate POM
6. Run test multiple times to verify stability

**Example Fix:**

**Flaky Flow:** Login → Navigate to Dashboard → Click Menu Item

**Page JSON Updates:**
```json
// login_page.json
{
  "elementName": "login_button",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 10000,
    "state": "visible"
  }
}

// dashboard_page.json
{
  "elementName": "menu_item",
  "locatorChain": "first",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 15000,
    "state": "visible"
  }
}
```

---

### Pattern 5: Dynamic Content Not Found

**Error Message:**
```
AssertionError: Element not found or timeout
```

**Root Cause:** Dynamic locator not properly configured or parameter not passed correctly.

**Solution:** Ensure `isDynamic: true` and `dynamicParameter` are set correctly in page JSON.

**Steps:**
1. Verify locator value contains `${parameter_name}` placeholder
2. Ensure `isDynamic: true` is set
3. Ensure `dynamicParameter` matches the placeholder name exactly
4. Verify step definition passes the parameter correctly
5. Regenerate POM
6. Re-run the test

**Example Fix:**

**Before:**
```json
{
  "elementName": "account_link",
  "locatorIdentifierValue": "link[name='${account_id}']",
  "elementActionMethods": "click"
  // Missing isDynamic and dynamicParameter
}
```

**After:**
```json
{
  "elementName": "account_link",
  "locatorIdentifierValue": "link[name='${account_id}']",
  "elementActionMethods": "click",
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

**Step Definition:**
```python
@when('the user clicks account "{account_id}"')
def click_account(page, accounts_page, account_id, logger):
    accounts_page.click_link_account_link(account_id)  # Parameter passed correctly
    logger.info(f"Clicked account: {account_id}")
```

---

## Systematic Test Fixing Workflow

### Step 1: Identify the Failure

1. **Read the error message carefully:**
   - Note the exact error type (TimeoutError, strict mode violation, etc.)
   - Identify the failing element/locator
   - Note the timeout value if applicable

2. **Check the test output:**
   - Look for screenshots or HTML snapshots (if configured)
   - Review the step that failed
   - Check if it's a consistent failure or intermittent

3. **Review the step definition:**
   - Identify which page object method is being called
   - Check if wait actions are being used
   - Verify parameters are passed correctly

### Step 2: Locate the Page JSON File

1. **Find the relevant page JSON:**
   - Based on the page object class name used in the step
   - Location: `<PROJECT_PATH>/pagejsons_playwright/<page_name>_page.json`

2. **Open the file and locate the element:**
   - Search for `elementName` matching the failing element
   - Review current configuration

### Step 3: Apply Framework Fix

Based on the error type, apply the appropriate fix:

| Error Type | Fix to Apply |
|------------|--------------|
| Strict mode violation | Add `"locatorChain": "first"` |
| Timeout / Element not found | Add `waitAction` with appropriate type |
| Network idle timeout | Replace with element-specific `waitAction` |
| Flaky/intermittent failures | Add `waitAction` to all elements in flow |
| Dynamic locator issues | Verify `isDynamic` and `dynamicParameter` |

### Step 4: Update Page JSON

1. **Edit the element definition:**
   - Add the required fields (`locatorChain`, `waitAction`, etc.)
   - Use appropriate timeout values (see timeout guidelines below)
   - Ensure JSON syntax is valid

2. **Validate the JSON:**
   ```bash
   python collab/ui/utils/pom_generator/page_json_manager.py <project_path> validate <filename>
   ```

### Step 5: Regenerate Page Objects

```bash
cd src/projects/<project_name>
python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
```

### Step 6: Verify the Fix

1. **Run the test:**
   ```bash
   cd src
   python -m pytest projects/<project_name>/tests/step_defs/test_<feature>_steps.py::<test_function> -v
   ```

2. **If still failing:**
   - Check if timeout needs adjustment
   - Verify wait state is correct (`visible` vs `attached`)
   - Consider if multiple fixes are needed (both wait and chaining)

3. **For flaky tests:**
   - Run the test multiple times (3-5 runs)
   - Verify consistent pass rate

---

## Timeout Guidelines

### Choosing the Right Timeout

| Element Type | Recommended Timeout | Reason |
|--------------|---------------------|--------|
| Static elements | 10000 ms | Fast-loading, always present |
| AJAX-loaded elements | 30000 ms (default) | Standard async content |
| Heavy data/charts | 45000-60000 ms | Slow rendering |
| Loading spinners | 15000-20000 ms | Should disappear quickly |

### Wait State Selection

| State | When to Use | Example |
|-------|-------------|---------|
| `visible` | Element must be visible in viewport | Buttons, links, form fields |
| `hidden` | Element must disappear | Loading spinners, modals |
| `attached` | Element exists in DOM (may be off-screen) | Elements in collapsed sections |
| `detached` | Element must be removed | Temporary notifications |

---

## Common Fix Combinations

### Fix 1: Strict Mode + Timeout (Most Common)

**When:** Multiple elements match AND element loads dynamically

**Fix:**
```json
{
  "locatorChain": "first",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  }
}
```

### Fix 2: Dynamic + Wait + Chain

**When:** Dynamic locator with multiple matches that loads asynchronously

**Fix:**
```json
{
  "locatorChain": "first",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  },
  "isDynamic": true,
  "dynamicParameter": "patient_name"
}
```

### Fix 3: Loading Indicator Pattern

**When:** Need to wait for loading to complete before proceeding

**Fix:**
```json
{
  "elementName": "loading_spinner",
  "waitAction": {
    "type": "wait_for_hidden",
    "timeout": 20000,
    "state": "hidden"
  }
}
```

**Usage in Step Definition:**
```python
@when('the user submits the form')
def submit_form(page, form_page, logger):
    form_page.click_btn_submit_button()
    form_page.get_text_div_loading_spinner()  # Waits for spinner to hide
    logger.info("Form submitted")
```

---

## Debugging Tips

### 1. Enable Playwright Debug Mode

Add to `conftest.py` or test file:
```python
import os
os.environ['PWDEBUG'] = '1'  # Opens Playwright Inspector
```

### 2. Add Screenshots on Failure

In `conftest.py`:
```python
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        page = item.funcargs.get("page")
        if page:
            page.screenshot(path=f"screenshots/{item.name}_failure.png")
```

### 3. Use Playwright Codegen for Locator Verification

```bash
playwright codegen <url>
```

### 4. Check Generated POM Code

After regenerating, verify the generated method includes the expected wait/chaining:
```python
# Check: src/projects/<project>/pageobjects/pw_pages/<PageName>.py
```

---

## Best Practices Summary

1. **Always use `locatorChain: "first"`** when multiple elements match
2. **Add `waitAction`** for any element that loads dynamically
3. **Use appropriate timeouts** based on element type and loading behavior
4. **Combine fixes** when multiple issues exist (strict mode + timeout)
5. **Test fixes multiple times** to ensure stability
6. **Update page JSON, not step definitions** - let the framework handle waits
7. **Use `wait_for_hidden`** for loading indicators that must disappear
8. **Verify dynamic locators** have `isDynamic: true` and correct `dynamicParameter`
9. **Always use JSON-driven page object methods** - Never hardcode locators in step definitions
10. **Use class variables with `.format()`** - Never use hardcoded f-strings for dynamic locators

---

## Quick Reference: Error → Fix Mapping

| Error Message Contains | Fix |
|------------------------|-----|
| "strict mode violation" | Add `"locatorChain": "first"` |
| "Timeout" or "not found" | Add `waitAction` with appropriate timeout |
| "networkidle" timeout | Replace with element-specific `waitAction` |
| Intermittent failures | Add `waitAction` to all elements in flow |
| Dynamic parameter issues | Verify `isDynamic` and `dynamicParameter` |

---

## Example: Complete Fix Workflow

**Initial Error:**
```
playwright._impl._errors.Error: Locator.click: Error: strict mode violation: 
locator("role=button[name='Save']") resolved to 3 elements
```

**Step 1:** Identify element: `save_button` in `form_page.json`

**Step 2:** Check current JSON:
```json
{
  "elementName": "save_button",
  "elementType": "Button",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "button[name='Save']",
  "elementActionMethods": "click"
}
```

**Step 3:** Apply fix - add chaining:
```json
{
  "elementName": "save_button",
  "elementType": "Button",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "button[name='Save']",
  "elementActionMethods": "click",
  "locatorChain": "first",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 10000,
    "state": "visible"
  }
}
```

**Step 4:** Regenerate POM:
```bash
python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
```

**Step 5:** Verify fix:
```bash
python -m pytest projects/<project>/tests/step_defs/test_form_steps.py::test_save_form -v
```

**Result:** Test passes consistently ✅
