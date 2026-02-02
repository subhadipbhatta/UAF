---
applyTo: src/projects/salesforce*/**/tests/**, src/projects/salesforce*/**/conftest.py
---

# Salesforce Wait Strategy

## ⚠️ CRITICAL: NEVER Use networkidle

Salesforce Lightning has continuous background network activity:
- Real-time data updates
- Long polling for notifications
- Background API calls
- Component refresh cycles

**`networkidle` will TIMEOUT. Always use element-based waits.**

## ❌ WRONG
```python
page.wait_for_load_state('networkidle', timeout=30000)  # WILL TIMEOUT
```

## ✅ CORRECT - Element-Based Waits in JSON
```json
{
  "elementName": "page_heading",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  }
}
```

## Wait Patterns

### After Navigation
Wait for key page element:
```json
{
  "elementName": "accounts_heading",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "span:has-text('Accounts')",
  "waitAction": {"type": "wait_for_visible", "timeout": 30000, "state": "visible"}
}
```

### After Search
Wait for results:
```json
{
  "elementName": "search_result",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "link[name='${search_term}']",
  "waitAction": {"type": "wait_for_visible", "timeout": 30000, "state": "visible"},
  "isDynamic": true,
  "dynamicParameter": "search_term"
}
```

### After Click - Dialog
Wait for dialog:
```json
{
  "elementName": "dialog_heading",
  "locatorIdentifierType": "text",
  "locatorIdentifierValue": "Create a Care Plan",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000, "state": "visible"}
}
```

### After Form Submit - Spinner
Wait for spinner to disappear:
```json
{
  "elementName": "loading_spinner",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "[data-test='loading']",
  "waitAction": {"type": "wait_for_hidden", "timeout": 20000, "state": "hidden"}
}
```

## Timeout Guidelines for Salesforce

| Element | Timeout |
|---------|---------|
| Static UI elements | 10000ms |
| Search results | 30000ms |
| Modal dialogs | 10000ms |
| Page load indicators | 45000ms |
| Lightning spinners | 20000ms |
| Record save operations | 30000ms |

## Step Definition Usage

### ✅ CORRECT
```python
@when('the user navigates to accounts')
def navigate_accounts(accounts_page, logger):
    # Wait handled by waitAction in JSON
    accounts_page.is_present_lb_accounts_heading()
    logger.info("Accounts page loaded")
```

### ❌ WRONG
```python
@when('the user navigates to accounts')
def navigate_accounts(page, logger):
    page.wait_for_load_state('networkidle')  # WILL TIMEOUT
```
