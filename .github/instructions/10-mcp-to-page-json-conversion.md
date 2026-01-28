# MCP Browser to Page JSON Conversion Guide

## Overview
When using Playwright MCP server for E2E browsing, you'll capture locators in Playwright format. **ALWAYS convert these to Page JSON format** before using them in tests.

## Conversion Rules

### Rule 1: Role-Based Locators (Preferred)

**MCP Output:**
```python
page.get_by_role("button", name="Save")
page.get_by_role("combobox", name="Status").first
page.get_by_role("searchbox", name="Search this list...")
page.get_by_role("link", name="John Doe").first
```

**Page JSON:**
```json
{
  "elementName": "save_button",
  "elementType": "Button",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "button[name='Save']",
  "elementActionMethods": "click",
  "elementVerificationMethods": "verifyIsElementPresent"
},
{
  "elementName": "status_dropdown",
  "elementType": "ComboBox",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "combobox[name='Status']",
  "locatorChain": "first",
  "elementActionMethods": "selectByText,getAllSelectedTexts",
  "elementVerificationMethods": "verifyIsElementPresent"
},
{
  "elementName": "search_box",
  "elementType": "TextBox",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "searchbox[name='Search this list...']",
  "elementActionMethods": "inputText,clearText,getValue",
  "elementVerificationMethods": "verifyIsElementPresent,verifyElementValue"
},
{
  "elementName": "patient_link_dynamic",
  "elementType": "Link",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "link[name='${patient_name}']",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "patient_name",
  "elementActionMethods": "click,getText",
  "elementVerificationMethods": "verifyIsElementPresent"
}
```

### Rule 2: Complex CSS Selectors

**MCP Output:**
```python
page.locator('article:has-text("Cases") button:has-text("New")').first
page.locator('div.slds-modal.slds-fade-in-open')
page.locator('p:has-text("Priority") + p')
```

**Page JSON:**
```json
{
  "elementName": "new_case_button",
  "elementType": "Button",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "article:has-text(\"Cases\") button:has-text(\"New\")",
  "locatorChain": "first",
  "elementActionMethods": "click",
  "elementVerificationMethods": "verifyIsElementPresent"
},
{
  "elementName": "edit_modal",
  "elementType": "Div",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "div.slds-modal.slds-fade-in-open",
  "elementActionMethods": "getText",
  "elementVerificationMethods": "verifyIsElementPresent",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000, "state": "visible"}
},
{
  "elementName": "priority_value",
  "elementType": "Label",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "p:has-text(\"Priority\") + p",
  "elementActionMethods": "getText",
  "elementVerificationMethods": "verifyIsElementPresent,verifyElementText"
}
```

### Rule 3: Adding Wait Actions

**When to add:**
- Modal dialogs that appear after clicking
- Dynamic content that loads asynchronously
- Elements that appear after network requests

**Page JSON:**
```json
{
  "elementName": "account_link",
  "elementType": "Link",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "link[name='Accounts']",
  "elementActionMethods": "click",
  "elementVerificationMethods": "verifyIsElementPresent",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  }
}
```

### Rule 4: Locator Chaining

**When to use `.first`:**
- Multiple elements match the selector
- Lists or tables where you want the first item
- Salesforce related lists with duplicate names

**Page JSON:**
```json
{
  "elementName": "patient_link",
  "elementType": "Link",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "link[name='John Doe']",
  "locatorChain": "first",
  "elementActionMethods": "click"
}
```

## Common Mistakes

### ❌ Mistake 1: Using MCP Locators Directly in Step Definitions
```python
# WRONG - Don't do this!
@when('I search for "{term}"')
def search(context, term):
    page = context['page']
    search_box = page.get_by_role("searchbox", name="Search this list...")
    search_box.fill(term)
```

### ✅ Correct: Convert to Page JSON, Use Page Object
```json
// In page JSON
{
  "elementName": "search_box",
  "elementType": "TextBox",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "searchbox[name='Search this list...']",
  "elementActionMethods": "inputText,clearText"
}
```

```python
# In step definition
@when('I search for "{term}"')
def search(context, term):
    page = context['page']
    accounts_list = AccountsListPage(page)
    accounts_list.input_text_tb_search_box(term)
```

### ❌ Mistake 2: Incorrect Locator Format
```json
// WRONG - Missing quotes around name value
{
  "locatorIdentifierValue": "button[name=Save]"
}
```

```json
// CORRECT - Single quotes around name value
{
  "locatorIdentifierValue": "button[name='Save']"
}
```

### ❌ Mistake 3: Not Handling Multiple Matches
```python
# MCP shows: page.get_by_role("link", name="John Doe").first
```

```json
// WRONG - Missing locatorChain
{
  "locatorIdentifierValue": "link[name='John Doe']"
}

// CORRECT - Includes locatorChain
{
  "locatorIdentifierValue": "link[name='John Doe']",
  "locatorChain": "first"
}
```

## Quick Reference

| MCP Format | Page JSON locatorIdentifierType | Example |
|------------|--------------------------------|---------|
| `page.get_by_role(...)` | `"role"` | `"role\|button[name='Save']"` |
| `page.locator('css')` | `"css_selector"` | `"css_selector\|div.slds-modal"` |
| `page.locator('xpath=...')` | `"xpath"` | `"xpath\|//button[@name='Save']"` |
| `page.locator('text=...')` | `"text"` | `"text\|Save"` |
| `.first` | Add `"locatorChain": "first"` | N/A |
| `.last` | Add `"locatorChain": "last"` | N/A |
| `.nth(2)` | Add `"locatorChain": "nth"` | N/A |

## Workflow Summary

1. ✅ Browse with Playwright MCP server
2. ✅ Capture locators from MCP snapshots (e.g., `page.get_by_role(...)`)
3. ✅ Convert to Page JSON format using this guide
4. ✅ Add to appropriate `*_page.json` file
5. ✅ Run POM generator: `python auto_pom_generator_playwright.py write`
6. ✅ Use generated Page Object methods in step definitions
7. ❌ NEVER copy-paste MCP locators directly into step definitions
