# Salesforce-Specific Locator Strategies

## ⚠️ CRITICAL: All Locators MUST Be in Page JSON

**NEVER hardcode locators in step definitions or page objects!**

### ✅ CORRECT Workflow:
1. Browse with Playwright MCP server → Capture locators
2. Convert MCP locators to Page JSON format (see examples below)
3. Generate Page Objects: `python auto_pom_generator_playwright.py write`
4. Use Page Object methods in step definitions

### ❌ INCORRECT - Don't Copy-Paste MCP Locators:
```python
# ❌ WRONG - Hardcoded in step definition
page.get_by_role("searchbox", name="Search this list...").first
page.locator('article:has-text("Cases") button:has-text("New")').first
page.get_by_role("combobox", name="Status").first
```

```python
# ✅ CORRECT - Use Page Object method
accounts_list = AccountsListPage(page)
accounts_list.input_text_tb_search_box("John Doe")
```

## Quick Reference

### ✅ DO THIS:
- Convert ALL MCP locators to Page JSON format (see conversion examples below)
- Use `role` locators with `name` attribute: `"role|button[name='New']"`
- Use `css_selector` with `has-text()` for complex elements: `"css_selector|article:has-text(\"Cases\") button:has-text(\"New\")"`
- Always add `waitAction` to elements (never use `networkidle`)
- Add `locatorChain: "first"` when multiple elements match
- Use page object methods in step definitions

### ❌ DON'T DO THIS:
- Hardcode `page.get_by_role()` or `page.locator()` in step definitions
- Use `networkidle` waits (will timeout in Salesforce)
- Use CSS classes (change frequently)
- Use XPath with positions (fragile)
- Copy-paste MCP locators directly into step definitions
- Use `page.wait_for_load_state('networkidle')`

## MCP Browser to Page JSON Conversion

### Pattern 1: Role-Based Locators (Most Common)

**MCP Output:**
```python
page.get_by_role("searchbox", name="Search this list...").first
page.get_by_role("button", name="Save")
page.get_by_role("combobox", name="Status").first
page.get_by_role("link", name="John Doe").first
```

**Convert to Page JSON:**
```json
{
  "elementName": "search_box",
  "elementType": "TextBox",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "searchbox[name='Search this list...']",
  "locatorChain": "first",
  "elementActionMethods": "inputText,clearText"
},
{
  "elementName": "save_button",
  "elementType": "Button",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "button[name='Save']",
  "elementActionMethods": "click"
},
{
  "elementName": "status_dropdown",
  "elementType": "ComboBox",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "combobox[name='Status']",
  "locatorChain": "first",
  "elementActionMethods": "selectByText,getAllSelectedTexts"
},
{
  "elementName": "patient_link_dynamic",
  "elementType": "Link",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "link[name='${patient_name}']",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "patient_name",
  "elementActionMethods": "click"
}
```

### Pattern 2: Complex CSS Selectors

**MCP Output:**
```python
page.locator('article:has-text("Cases") button:has-text("New")').first
page.locator('div.slds-modal.slds-fade-in-open')
```

**Convert to Page JSON:**
```json
{
  "elementName": "new_case_button",
  "elementType": "Button",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "article:has-text(\"Cases\") button:has-text(\"New\")",
  "locatorChain": "first",
  "elementActionMethods": "click"
},
{
  "elementName": "edit_modal",
  "elementType": "Div",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "div.slds-modal.slds-fade-in-open",
  "elementActionMethods": "getText",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000, "state": "visible"}
}
```

### Locator Priority:
1. **Role-based** (`role|button[name='...']`) - Most stable
2. **CSS with has-text** (`css_selector|span:has-text('...')`) - For headings
3. **Text locators** (`text|Patient Card`) - For simple text
4. **Data attributes** - When available

---

## Overview

Salesforce Lightning applications have unique DOM structures and dynamic rendering patterns that require specific locator strategies for stability. This guide provides best practices for creating stable, maintainable locators for Salesforce Health Cloud and other Lightning applications.

## ⚠️ CRITICAL: Element-Based Waits, Not Network Idle

**NEVER use `networkidle` waits in Salesforce Lightning applications.** Salesforce uses continuous background network activity (long polling, real-time updates), making `networkidle` unreliable and prone to timeouts.

**✅ ALWAYS use element-based waits** configured in page JSON files with `waitAction`.

### Why Network Idle Fails in Salesforce

Salesforce Lightning applications maintain persistent connections for:
- Real-time data updates
- Long polling for notifications
- Background API calls
- Component refresh cycles

This means `networkidle` will **never** be reached, causing test timeouts.

### Solution: Element-Based Waits

Instead of waiting for network idle, wait for **specific elements** that indicate the page/action is complete:

```json
{
  "elementName": "accounts_heading",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "span:has-text('Accounts')",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  }
}
```

This ensures tests wait for actual UI elements rather than network activity.

## Stable Locator Strategies for Salesforce

### Strategy 1: Role-Based Locators (Most Stable)

**Best for:** Buttons, links, form fields, tabs, menu items

**Format:**
```json
{
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "button[name='New']"
}
```

**Examples:**
```json
// Buttons
{"locatorIdentifierType": "role", "locatorIdentifierValue": "button[name='Save']"}
{"locatorIdentifierType": "role", "locatorIdentifierValue": "button[name='More Tabs']"}

// Links
{"locatorIdentifierType": "role", "locatorIdentifierValue": "link[name='John Doe']"}

// Form Fields
{"locatorIdentifierType": "role", "locatorIdentifierValue": "searchbox[name='Search this list...']"}
{"locatorIdentifierType": "role", "locatorIdentifierValue": "textbox[name='Care Plan Name']"}

// Tabs
{"locatorIdentifierType": "role", "locatorIdentifierValue": "tab[name='Details']"}
{"locatorIdentifierType": "role", "locatorIdentifierValue": "tab[name='Care Plan']"}

// Menu Items
{"locatorIdentifierType": "role", "locatorIdentifierValue": "menuitem[name='Care Plan']"}
```

**Why this works:**
- Salesforce Lightning uses ARIA roles consistently
- Less affected by CSS class changes
- More semantic and accessible
- Works across different Lightning themes

### Strategy 2: CSS Selectors with `has-text()` (For Headings/Labels)

**Best for:** Headings, labels, text content that doesn't have role attributes

**Format:**
```json
{
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "span:has-text('Accounts')"
}
```

**Examples:**
```json
// Page Headings
{"locatorIdentifierType": "css_selector", "locatorIdentifierValue": "span:has-text('Accounts')"}
{"locatorIdentifierType": "css_selector", "locatorIdentifierValue": "h1:has-text('Patient Card')"}

// Section Labels
{"locatorIdentifierType": "css_selector", "locatorIdentifierValue": "span:has-text('Recent Records')"}
```

**Why this works:**
- Targets text content directly
- Less affected by DOM structure changes
- Works when role attributes aren't available

### Strategy 3: Text Locators (For Simple Text Content)

**Best for:** Simple text elements, labels without complex structure

**Format:**
```json
{
  "locatorIdentifierType": "text",
  "locatorIdentifierValue": "Patient Card"
}
```

**Examples:**
```json
{"locatorIdentifierType": "text", "locatorIdentifierValue": "Patient Card"}
{"locatorIdentifierType": "text", "locatorIdentifierValue": "Status"}
```

**When to use:**
- Simple text labels
- Static content that doesn't change
- Elements without role attributes

### Strategy 4: Data Attributes (When Available)

**Best for:** Elements with `data-testid` or `data-test` attributes

**Format:**
```json
{
  "locatorIdentifierType": "data-testid",
  "locatorIdentifierValue": "care-plan-name-field"
}
```

**Or CSS selector:**
```json
{
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "[data-test='care-plan-name']"
}
```

**Note:** Salesforce doesn't always provide data-test attributes, so this is less common.

## Locator Priority Order for Salesforce

1. **Role-based** (`role|button[name='...']`) - Most stable, preferred
2. **CSS with has-text** (`css_selector|span:has-text('...')`) - For headings/labels
3. **Text locators** (`text|Patient Card`) - For simple text
4. **Data attributes** (`data-testid|...` or `css_selector|[data-test='...']`) - When available
5. **XPath** - Last resort, avoid if possible

## Handling Multiple Matching Elements

**Problem:** Salesforce often renders multiple instances of the same element (e.g., multiple "More Tabs" buttons in different regions).

**Solution:** Always add `locatorChain: "first"` to page JSON:

```json
{
  "elementName": "more_tabs_button",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "button[name='More Tabs']",
  "locatorChain": "first",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 10000,
    "state": "visible"
  }
}
```

## Dynamic Content Patterns

### Pattern 1: Search Results

**Scenario:** Patient links that appear after search

**JSON:**
```json
{
  "elementName": "patient_link",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "link[name='${patient_name}']",
  "isDynamic": true,
  "dynamicParameter": "patient_name",
  "locatorChain": "first",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  }
}
```

### Pattern 2: Record-Specific Elements

**Scenario:** Elements that vary by record ID or name

**JSON:**
```json
{
  "elementName": "account_row",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "[data-account-id='${account_id}']",
  "isDynamic": true,
  "dynamicParameter": "account_id",
  "locatorChain": "first",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  }
}
```

## Element-Based Wait Strategy

### Replace Network Idle with Element Waits

**❌ WRONG - Network Idle (Unreliable in Salesforce):**
```python
page.wait_for_load_state('networkidle', timeout=30000)  # ❌ Times out in Salesforce
```

**✅ CORRECT - Element-Based Wait (Configured in JSON):**
```json
{
  "elementName": "patient_card",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  }
}
```

**Step Definition:**
```python
# Wait handled automatically by page object method
patient_detail_page.is_present_lb_patient_card_text()  # Includes waitAction from JSON
```

### Common Wait Patterns for Salesforce

#### Pattern 1: Wait for Page Load

**After navigation, wait for a key element:**

```json
{
  "elementName": "page_heading",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "heading[name='Accounts']",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  }
}
```

#### Pattern 2: Wait for Search Results

**After search, wait for results:**

```json
{
  "elementName": "search_result",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "link[name='${search_term}']",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  }
}
```

#### Pattern 3: Wait for Dialog/Modal

**After clicking button, wait for dialog:**

```json
{
  "elementName": "dialog_heading",
  "locatorIdentifierType": "text",
  "locatorIdentifierValue": "Create a Care Plan",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 10000,
    "state": "visible"
  }
}
```

#### Pattern 4: Wait for Loading to Complete

**Wait for spinner to disappear:**

```json
{
  "elementName": "loading_spinner",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "[data-test='loading']",
  "waitAction": {
    "type": "wait_for_hidden",
    "timeout": 20000,
    "state": "hidden"
  }
}
```

## Detailed Step-by-Step: Creating Stable Salesforce Locators

### Step 1: Navigate and Take Snapshot

```python
mcp_playwright_browser_navigate(url="<salesforce_url>")
mcp_playwright_browser_snapshot()  # Capture page structure
```

### Step 2: Analyze Snapshot Output

**Look for in snapshot:**
- **Role attributes**: `role="button"`, `role="link"`, `role="textbox"`, `role="searchbox"`
- **Accessible names**: `name="New"`, `name="Save"`, `name="Search this list..."`
- **Text content**: Headings like "Accounts", "Patient Card", "Care Plan"
- **Data attributes**: `data-testid`, `data-test` (if available, less common in Salesforce)

**Example snapshot analysis:**
```
Button: "New" (role="button", name="New")  → Use: "role|button[name='New']"
Link: "John Doe" (role="link", name="John Doe")  → Use: "role|link[name='John Doe']"
Heading: "Accounts" (text in span)  → Use: "css_selector|span:has-text('Accounts')"
```

### Step 3: Choose Locator Strategy (Priority Order)

**Decision Tree:**
1. **Has `role` AND `name`?** → Use `role|button[name='...']` ✅ **MOST STABLE**
2. **Is heading/label without role?** → Use `css_selector|span:has-text('...')`
3. **Is simple static text?** → Use `text|Patient Card`
4. **Has data-testid/data-test?** → Use `data-testid|...` or `css_selector|[data-test='...']`
5. **Last resort** → Use XPath (avoid if possible)

### Step 4: Create Page JSON Entry

**For each element, create complete JSON entry:**

```json
{
  "elementName": "new_button",  // snake_case from element text/name
  "elementType": "Button",  // From snapshot element type
  "locatorIdentifierType": "role",  // ✅ Preferred for Salesforce
  "locatorIdentifierValue": "button[name='New']",  // ✅ Stable - uses role + name
  "elementActionMethods": "click,getText,getAttribute",
  "elementVerificationMethods": "verifyIsElementPresent,verifyElementText",
  "locatorChain": "first",  // ✅ Add if snapshot shows multiple matches
  "waitAction": {  // ✅ ALWAYS add - replaces networkidle
    "type": "wait_for_visible",
    "timeout": 10000,  // 10s for fast elements, 30s for slow
    "state": "visible"
  }
}
```

**For dynamic elements (search results, record links):**
```json
{
  "elementName": "patient_link",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "link[name='${patient_name}']",  // ✅ Dynamic placeholder
  "isDynamic": true,  // ✅ Required for dynamic locators
  "dynamicParameter": "patient_name",  // ✅ Parameter name
  "locatorChain": "first",  // ✅ Multiple results possible
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,  // Longer timeout for search results
    "state": "visible"
  }
}
```

### Step 5: Regenerate POM

```bash
cd <PROJECT_PATH>
python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
```

### Step 6: Use in Step Definitions (JSON-Driven)

```python
@when('the user clicks New button')
def click_new(page, accounts_list_page, logger):
    # ✅ Wait and click handled automatically by JSON configuration
    # ✅ NO networkidle needed - waitAction handled in JSON
    accounts_list_page.click_btn_new_button()
    logger.info("Clicked New button")
```

**For dynamic elements:**
```python
@when('the user clicks patient "{patient_name}"')
def click_patient(page, accounts_list_page, patient_name, logger):
    # ✅ Wait, chaining, and click all handled by JSON
    accounts_list_page.click_link_patient_link_dynamic(patient_name)
    logger.info(f"Clicked patient: {patient_name}")
```

## Common Salesforce Element Patterns

### Pattern 1: List View Buttons

```json
{
  "elementName": "new_button",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "button[name='New']",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

### Pattern 2: Search Fields

```json
{
  "elementName": "search_field",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "searchbox[name='Search this list...']",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

### Pattern 3: Record Links (Dynamic)

```json
{
  "elementName": "record_link",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "link[name='${record_name}']",
  "isDynamic": true,
  "dynamicParameter": "record_name",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 30000}
}
```

### Pattern 4: Tab Navigation

```json
{
  "elementName": "care_plan_tab",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "tab[name='Care Plan']",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

### Pattern 5: Menu Items

```json
{
  "elementName": "care_plan_menu_item",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "menuitem[name='Care Plan']",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 20000}
}
```

### Pattern 6: Page Headings

```json
{
  "elementName": "page_heading",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "span:has-text('Accounts')",
  "waitAction": {"type": "wait_for_visible", "timeout": 20000}
}
```

## Avoiding Unstable Locators

### ❌ Avoid These Patterns:

1. **CSS Classes** - Salesforce changes classes frequently
   ```json
   // ❌ WRONG
   {"locatorIdentifierType": "css_selector", "locatorIdentifierValue": ".slds-button"}
   ```

2. **XPath with Position** - Breaks when DOM order changes
   ```json
   // ❌ WRONG
   {"locatorIdentifierType": "xpath", "locatorIdentifierValue": "//button[1]"}
   ```

3. **Complex CSS Selectors** - Too fragile
   ```json
   // ❌ WRONG
   {"locatorIdentifierType": "css_selector", "locatorIdentifierValue": "div.slds-grid > div:nth-child(2) > button"}
   ```

4. **ID Attributes** - Salesforce IDs are often dynamic
   ```json
   // ❌ WRONG (unless static)
   {"locatorIdentifierType": "id", "locatorIdentifierValue": "j_id0:j_id1:button"}
   ```

### ✅ Use These Patterns Instead:

1. **Role + Name** - Most stable
   ```json
   // ✅ CORRECT
   {"locatorIdentifierType": "role", "locatorIdentifierValue": "button[name='Save']"}
   ```

2. **CSS with has-text** - For headings
   ```json
   // ✅ CORRECT
   {"locatorIdentifierType": "css_selector", "locatorIdentifierValue": "span:has-text('Accounts')"}
   ```

3. **Text Locator** - For simple text
   ```json
   // ✅ CORRECT
   {"locatorIdentifierType": "text", "locatorIdentifierValue": "Patient Card"}
   ```

## Complete Example: Stable Salesforce Page JSON

```json
[
  {
    "pageName": "AccountsListPage",
    "operation": "create",
    "parentClassName": "NA",
    "childClassNames": "NA",
    "locators": [
      {
        "elementName": "new_button",
        "elementType": "Button",
        "locatorIdentifierType": "role",
        "locatorIdentifierValue": "button[name='New']",
        "elementActionMethods": "click",
        "elementVerificationMethods": "verifyIsElementPresent",
        "locatorChain": "first",
        "waitAction": {
          "type": "wait_for_visible",
          "timeout": 10000,
          "state": "visible"
        }
      },
      {
        "elementName": "search_field",
        "elementType": "TextBox",
        "locatorIdentifierType": "role",
        "locatorIdentifierValue": "searchbox[name='Search this list...']",
        "elementActionMethods": "setText,getValue,clearText",
        "elementVerificationMethods": "verifyIsElementPresent",
        "waitAction": {
          "type": "wait_for_visible",
          "timeout": 10000,
          "state": "visible"
        }
      },
      {
        "elementName": "accounts_heading",
        "elementType": "Label",
        "locatorIdentifierType": "css_selector",
        "locatorIdentifierValue": "span:has-text('Accounts')",
        "elementActionMethods": "getText",
        "elementVerificationMethods": "verifyIsElementPresent",
        "waitAction": {
          "type": "wait_for_visible",
          "timeout": 20000,
          "state": "visible"
        }
      },
      {
        "elementName": "patient_link",
        "elementType": "Link",
        "locatorIdentifierType": "role",
        "locatorIdentifierValue": "link[name='${patient_name}']",
        "elementActionMethods": "click,getText",
        "elementVerificationMethods": "verifyIsElementPresent",
        "locatorChain": "first",
        "waitAction": {
          "type": "wait_for_visible",
          "timeout": 30000,
          "state": "visible"
        },
        "isDynamic": true,
        "dynamicParameter": "patient_name"
      }
    ]
  }
]
```

## Migration Checklist: Network Idle → Element Waits

When updating existing tests:

- [ ] Identify all `page.wait_for_load_state('networkidle')` calls
- [ ] Find the element that should appear after navigation/action
- [ ] Add that element to page JSON with `waitAction`
- [ ] Regenerate POM
- [ ] Replace `networkidle` wait with page object method call
- [ ] Remove hardcoded `page.get_by_role()` waits
- [ ] Test to verify stability

## Step-by-Step Guide: Creating Stable Salesforce Page JSON

### Step 1: Navigate and Take Snapshot
```python
mcp_playwright_browser_navigate(url="<salesforce_url>")
mcp_playwright_browser_snapshot()  # Analyze output for stable locators
```

### Step 2: Identify Stable Locators from Snapshot

**Look for in snapshot output:**
- `role="button"` with `name="New"` → Use `"role|button[name='New']"`
- `role="link"` with `name="John Doe"` → Use `"role|link[name='John Doe']"`
- Heading text "Accounts" → Use `"css_selector|span:has-text('Accounts')"`
- Search field → Use `"role|searchbox[name='Search this list...']"`

### Step 3: Create Page JSON Element

**For each element, create JSON entry:**

```json
{
  "elementName": "new_button",
  "elementType": "Button",
  "locatorIdentifierType": "role",  // ✅ Preferred for Salesforce
  "locatorIdentifierValue": "button[name='New']",  // ✅ Stable
  "elementActionMethods": "click",
  "elementVerificationMethods": "verifyIsElementPresent",
  "locatorChain": "first",  // ✅ Add if multiple matches possible
  "waitAction": {  // ✅ ALWAYS add - replaces networkidle
    "type": "wait_for_visible",
    "timeout": 10000,
    "state": "visible"
  }
}
```

### Step 4: Regenerate POM

```bash
python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
```

### Step 5: Use in Step Definitions

```python
@when('the user clicks New button')
def click_new(page, accounts_list_page, logger):
    # ✅ Wait and click handled automatically by JSON configuration
    accounts_list_page.click_btn_new_button()
    # ✅ NO networkidle needed - waitAction handled in JSON
```

## Summary

**Key Principles:**
1. ✅ Use `role` locators with `name` attribute (most stable)
2. ✅ Use `css_selector` with `has-text()` for headings/labels
3. ✅ Always add `waitAction` to elements (never use `networkidle`)
4. ✅ Add `locatorChain: "first"` when multiple matches possible
5. ✅ Use dynamic locators with `isDynamic: true` for variable content
6. ✅ Use page object methods, never hardcoded Playwright calls

**Avoid:**
- ❌ CSS classes (change frequently)
- ❌ XPath with positions (fragile)
- ❌ `networkidle` waits (unreliable in Salesforce)
- ❌ Hardcoded locators in step definitions

**Remember:** 
- **Locators** → Define in JSON using stable strategies
- **Waits** → Configure in JSON with `waitAction` (never `networkidle`)
- **Chaining** → Add `locatorChain: "first"` when needed
- **Usage** → Always use page object methods in step definitions
