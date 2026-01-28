# JSON-Driven Best Practices

## Overview

This framework follows a **strict JSON-driven approach** for all locators and element interactions. All locators must be defined in page JSON files, and step definitions must use generated page object methods instead of hardcoded Playwright calls.

## Core Principle: Single Source of Truth

**Locators are defined ONCE in JSON files and used EVERYWHERE through generated page object methods.**

## ✅ CORRECT: JSON-Driven Approach

### Page JSON Definition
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

### Generated Page Object Method
```python
class AccountsListPage(BasePagePlaywright):
    link_patient_link_dynamic = "role|link[name='{}']"  # Class variable from JSON
    
    def click_link_patient_link_dynamic(self, patient_name):
        # Wait for element to be visible
        self.do.wait_for_visible(self.link_patient_link_dynamic.format(patient_name), timeout=30000)
        # Using first locator chaining
        self.do.click_first(self.link_patient_link_dynamic.format(patient_name))
        return self
```

### Step Definition Usage
```python
@when('the user clicks patient "{patient_name}"')
def click_patient(page, accounts_list_page, patient_name, logger):
    # ✅ Uses JSON-driven page object method
    # ✅ Wait action handled automatically
    # ✅ Locator chaining handled automatically
    accounts_list_page.click_link_patient_link_dynamic(patient_name)
```

## ❌ WRONG: Hardcoded Approaches

### ❌ Hardcoded f-strings in Generated Code
```python
# ❌ WRONG - Hardcoded f-string
def click_link_patient_link(self, patient_name):
    self.do.wait_for_visible(f"role|link[name='{patient_name}']", timeout=30000)
    self.do.click_first(f"role|link[name='{patient_name}']")
    return self
```

**Why this is wrong:**
- Duplicates locator definition
- Breaks single source of truth principle
- Makes maintenance harder

### ❌ Hardcoded Locators in Step Definitions
```python
# ❌ WRONG - Hardcoded Playwright calls
@when('the user clicks patient "{patient_name}"')
def click_patient(page, patient_name, logger):
    page.get_by_role("link", name=patient_name).first.wait_for(state="visible", timeout=30000)
    page.get_by_role("link", name=patient_name).first.click()
```

**Why this is wrong:**
- Bypasses page object model
- No wait actions from JSON
- No locator chaining from JSON
- Harder to maintain

## Key Rules

### Rule 1: Always Use Class Variables

**✅ CORRECT:**
```python
self.do.wait_for_visible(self.link_patient_link_dynamic.format(patient_name), timeout=30000)
```

**❌ WRONG:**
```python
self.do.wait_for_visible(f"role|link[name='{patient_name}']", timeout=30000)
```

### Rule 2: Always Use Page Object Methods in Step Definitions

**✅ CORRECT:**
```python
accounts_list_page.click_link_patient_link_dynamic(patient_name)
```

**❌ WRONG:**
```python
page.get_by_role("link", name=patient_name).first.click()
```

### Rule 3: Never Hardcode Wait Actions

**✅ CORRECT:**
```python
# Wait action defined in JSON, automatically applied
accounts_list_page.click_link_patient_link_dynamic(patient_name)
```

**❌ WRONG:**
```python
page.get_by_role("link", name=patient_name).first.wait_for(state="visible", timeout=30000)
page.get_by_role("link", name=patient_name).first.click()
```

### Rule 4: Use `.format()` for Dynamic Locators

**✅ CORRECT:**
```python
self.link_patient_link_dynamic.format(patient_name)
```

**❌ WRONG:**
```python
f"role|link[name='{patient_name}']"
```

## Benefits of JSON-Driven Approach

1. **Single Source of Truth**: Locator defined once in JSON
2. **Automatic Wait Actions**: Configured in JSON, applied automatically
3. **Automatic Locator Chaining**: Handled in JSON, no manual `.first` calls
4. **Easy Maintenance**: Update JSON → Regenerate → All tests benefit
5. **Consistency**: Same locator used everywhere
6. **Type Safety**: Generated methods have proper signatures
7. **Documentation**: JSON serves as documentation of page elements

## Migration Guide: Converting Hardcoded to JSON-Driven

### Step 1: Identify Hardcoded Locators

Find patterns like:
- `page.get_by_role(...)`
- `page.locator(...)`
- `f"role|link[name='{param}']"`

### Step 2: Add Element to Page JSON

```json
{
  "elementName": "patient_link",
  "locatorIdentifierValue": "link[name='${patient_name}']",
  "isDynamic": true,
  "dynamicParameter": "patient_name",
  "locatorChain": "first",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000
  }
}
```

### Step 3: Regenerate POM

```bash
python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
```

### Step 4: Update Step Definition

**Before:**
```python
page.get_by_role("link", name=patient_name).first.click()
```

**After:**
```python
accounts_list_page.click_link_patient_link_dynamic(patient_name)
```

## Common Patterns

### Pattern 1: Dynamic Search Results

**JSON:**
```json
{
  "elementName": "search_result",
  "locatorIdentifierValue": "link[name='${search_term}']",
  "isDynamic": true,
  "dynamicParameter": "search_term",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 30000}
}
```

**Usage:**
```python
accounts_list_page.click_link_search_result_dynamic(search_term)
```

### Pattern 2: Multiple Buttons with Same Text

**JSON:**
```json
{
  "elementName": "save_button",
  "locatorIdentifierValue": "button[name='Save']",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

**Usage:**
```python
form_page.click_btn_save_button()  # Automatically uses .first
```

### Pattern 3: Loading Indicators

**JSON:**
```json
{
  "elementName": "loading_spinner",
  "waitAction": {"type": "wait_for_hidden", "timeout": 20000}
}
```

**Usage:**
```python
form_page.get_text_div_loading_spinner()  # Waits for spinner to hide
```

## Verification Checklist

Before committing code, verify:

- [ ] No `page.get_by_role()` calls in step definitions
- [ ] No `page.locator()` calls in step definitions  
- [ ] No hardcoded f-strings in generated POM methods
- [ ] All dynamic locators use `.format()` on class variables
- [ ] All wait actions defined in JSON, not hardcoded
- [ ] All locator chaining defined in JSON, not hardcoded
- [ ] Step definitions use page object methods only

## Examples: Before and After

### Example 1: Search and Click

**❌ Before (Hardcoded):**
```python
@when('the user searches for "{term}"')
def search(page, term, logger):
    page.locator("[data-test='search']").fill(term)
    page.keyboard.press("Enter")
    page.get_by_role("link", name=term).first.wait_for(state="visible", timeout=30000)
    page.get_by_role("link", name=term).first.click()
```

**✅ After (JSON-Driven):**
```python
@when('the user searches for "{term}"')
def search(page, search_page, term, logger):
    search_page.input_text_tb_search_field(term)
    page.keyboard.press("Enter")
    search_page.click_link_result_dynamic(term)  # Wait and click handled automatically
```

### Example 2: Multiple Elements

**❌ Before (Hardcoded):**
```python
@when('the user clicks More Tabs')
def click_more_tabs(page, logger):
    page.get_by_role("button", name="More Tabs").first.click()
    page.get_by_role("menuitem", name="Care Plan").first.wait_for(state="visible", timeout=20000)
```

**✅ After (JSON-Driven):**
```python
@when('the user clicks More Tabs')
def click_more_tabs(page, patient_detail_page, logger):
    patient_detail_page.click_btn_more_tabs_button()  # Wait and .first handled in JSON
    patient_detail_page.is_present_btn_care_plan_menu_item()  # Wait handled in JSON
```

## Summary

**Always remember:**
1. Define locators in JSON files
2. Use generated page object methods
3. Never hardcode locators in step definitions
4. Never hardcode f-strings in generated code
5. Use class variables with `.format()` for dynamic locators
6. Let the framework handle waits and chaining through JSON configuration
