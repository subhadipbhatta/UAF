# Page JSON Creation and Validation

## PageJsonManager Utility

The framework includes a **PageJsonManager** utility for safe management of page JSON files. This utility ensures existing elements are preserved and new elements are validated before adding.

**Location**: `src/collab/ui/utils/pom_generator/page_json_manager.py`

### CLI Commands

```bash
# List all page JSON files in a project
python collab/ui/utils/pom_generator/page_json_manager.py <project_path> list

# Get summary of all files or a specific file
python collab/ui/utils/pom_generator/page_json_manager.py <project_path> summary [filename]

# List elements in a specific file
python collab/ui/utils/pom_generator/page_json_manager.py <project_path> elements <filename>

# Validate elements in a file against supported methods
python collab/ui/utils/pom_generator/page_json_manager.py <project_path> validate <filename>
```

### Python API Usage

```python
from collab.ui.utils.pom_generator.page_json_manager import PageJsonManager, create_element

# Initialize manager for a project
manager = PageJsonManager('projects/my_project')

# Check if file exists before creating
if manager.file_exists('login_page.json'):
    existing = manager.get_existing_element_names('login_page.json')
    print(f"Existing elements: {existing}")

# Compare new elements with existing ones
result = manager.compare_elements('cart_page.json', new_elements)
# Returns: {'existing': [...], 'new': [...], 'to_add': [...]}

# Safely add new elements (preserves existing, validates methods)
result = manager.add_elements('cart_page.json', new_elements)

# Validate an element before adding
is_valid, errors = manager.validate_element(element)

# Create a properly formatted element
element = create_element(
    name='login_button',
    element_type='Button',
    locator_type='css_selector',
    locator_value="[data-test='login-button']"
)

# Create element with wait action and chaining
element_with_wait = create_element(
    name='patient_link',
    element_type='Link',
    locator_type='role',
    locator_value="link[name='${patient_name}']",
    locator_chain='first',
    wait_action={
        'type': 'wait_for_visible',
        'timeout': 30000,
        'state': 'visible'
    },
    is_dynamic=True,
    dynamic_parameter='patient_name'
)
```

### Key Features

| Feature | Description |
|---------|-------------|
| **Preserve Existing** | Never modifies or deletes existing elements |
| **Validate Methods** | Checks action/verification methods against element type |
| **Compare Elements** | Identifies which elements are new vs existing |
| **Auto-Backup** | Creates timestamped backups before modifications |
| **CLI & API** | Use from command line or programmatically |

---

## Creating Page JSON Files

**⚠️ CRITICAL: MCP Server Required**

**Before creating any Page JSON files, you MUST:**
1. Have Playwright MCP Server installed and verified (see [00-mcp-server-setup.md](00-mcp-server-setup.md))
2. Navigate to the page using `mcp_playwright_browser_navigate()`
3. Take a snapshot using `mcp_playwright_browser_snapshot()` to capture element details
4. Extract element information ONLY from the snapshot output

**❌ NEVER create Page JSON files without:**
- Actually visiting the page via MCP server
- Taking a snapshot via `mcp_playwright_browser_snapshot()`
- Verifying elements exist in the snapshot

**Location**: `<PROJECT_PATH>/pagejsons_playwright/`

### Critical Rules:
1. **ONLY create JSONs for pages you actually navigated to** - Do NOT create JSONs for pages you didn't visit
2. **Get element references from snapshots** - Every element in JSON must come from an actual `mcp_playwright_browser_snapshot()` output (MCP tool - REQUIRED)
3. **Element names from snapshot text** - Use the element's visible text or data attributes to create snake_case names
4. **Selectors from accessibility snapshot** - Element selectors (`data-test`, `id`, `css_selector`) are shown in the snapshot
5. **Use stable Salesforce locators** - Prefer `role` locators with `name` attribute (see [Salesforce Locator Strategies](12-salesforce-locator-strategies.md))
6. **Always add waitAction** - Never rely on `networkidle`; use element-based waits configured in JSON
7. **Add locatorChain for multiple matches** - Use `"locatorChain": "first"` when multiple elements match (common in Salesforce)

### ⚠️ CRITICAL: Element-Based Waits for Salesforce

**Salesforce Lightning applications have continuous background network activity (long polling, real-time updates).** Using `networkidle` waits will cause timeouts.

**✅ ALWAYS configure `waitAction` in page JSON:**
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

**❌ NEVER use in step definitions:**
```python
page.wait_for_load_state('networkidle', timeout=30000)  # Will timeout in Salesforce
```

**✅ ALWAYS use page object methods (wait handled automatically):**
```python
accounts_list_page.is_present_lb_accounts_heading()  # Includes waitAction from JSON
```

### Stable Salesforce Locator Quick Guide

**Priority Order:**
1. **Role-based**: `"role|button[name='New']"` - Most stable, preferred
2. **CSS with has-text**: `"css_selector|span:has-text('Accounts')"` - For headings
3. **Text locators**: `"text|Patient Card"` - For simple text
4. **Data attributes**: `"data-testid|..."` or `"css_selector|[data-test='...']"` - When available

**Always add:**
- `waitAction` - Never use `networkidle`
- `locatorChain: "first"` - When multiple elements match

**See [Salesforce Locator Strategies](12-salesforce-locator-strategies.md) for complete detailed guidance.**

### Required JSON Format (Framework Standard)

```json
[
  {
    "pageName": "PageName",
    "operation": "create",
    "parentClassName": "NA",
    "childClassNames": "NA",
    "locators": [
      {
        "elementName": "element_name_snake_case",
        "elementType": "TextBox|Button|Link|DropDown|CheckBox|RadioButton|Label|Image|Div|TextArea|Iframe|ComboBox",
        "locatorIdentifierType": "css_selector|id|name|xpath|role|text|data-testid",
        "locatorIdentifierValue": "actual_selector_value",
        "elementActionMethods": "click,setText,getValue,clearText,getText,getAttribute,doubleClick",
        "elementVerificationMethods": "verifyIsElementPresent,verifyElementValue,verifyElementText"
      }
    ]
  }
]
```

### Extended JSON Format (With Wait Actions and Locator Chaining)

The framework supports optional fields for wait actions and locator chaining:

```json
[
  {
    "pageName": "PageName",
    "operation": "create",
    "parentClassName": "NA",
    "childClassNames": "NA",
    "locators": [
      {
        "elementName": "patient_link",
        "elementType": "Link",
        "locatorIdentifierType": "role",
        "locatorIdentifierValue": "link[name='${patient_name}']",
        "elementActionMethods": "click,getText",
        "elementVerificationMethods": "verifyIsElementPresent,verifyElementText",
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

#### Optional Fields Explained

- **`locatorChain`** (optional): String specifying locator chaining:
  - `"first"` - Use `.first` to select first matching element
  - `"last"` - Use `.last` to select last matching element  
  - `"nth"` - Use `.nth(index)` for specific index (currently defaults to first)
  
- **`waitAction`** (optional): Object specifying wait behavior before element interaction:
  - `type`: One of `"wait_for_visible"`, `"wait_for_hidden"`, `"wait_for_attached"`, `"wait_for_detached"`, or `"none"`
  - `timeout`: Integer milliseconds (default: 30000)
  - `state`: State to wait for - `"visible"`, `"hidden"`, `"attached"`, or `"detached"`
  
- **`isDynamic`** (optional): Boolean indicating if locator contains dynamic parameters (e.g., `${patient_name}`)

- **`dynamicParameter`** (optional): Comma-separated parameter names if `isDynamic` is true (e.g., `"patient_name"` or `"user_id,account_id"`)

#### Example: Dynamic Locator with Wait and Chaining

```json
{
  "elementName": "patient_link",
  "elementType": "Link",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "link[name='${patient_name}']",
  "elementActionMethods": "click",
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
```

This generates a method like:
```python
def click_link_patient_link(self, patient_name):
    # Wait for element to be visible
    self.do.wait_for_visible(self.link_patient_link_dynamic.format(patient_name), timeout=30000)
    # Using first locator chaining
    self.do.click_first(self.link_patient_link_dynamic.format(patient_name))
    return self
```

## When to Use Wait Actions and Locator Chaining

### When to Use Wait Actions

Use `waitAction` when:

1. **Elements load dynamically** - Elements that appear after AJAX calls, API responses, or animations
   ```json
   {
     "elementName": "search_results",
     "waitAction": {
       "type": "wait_for_visible",
       "timeout": 30000,
       "state": "visible"
     }
   }
   ```

2. **Elements disappear after actions** - Loading spinners, modals, or temporary messages
   ```json
   {
     "elementName": "loading_spinner",
     "waitAction": {
       "type": "wait_for_hidden",
       "timeout": 15000,
       "state": "hidden"
     }
   }
   ```

3. **Single Page Applications (SPAs)** - Elements that may not be immediately available after navigation
   ```json
   {
     "elementName": "patient_card",
     "waitAction": {
       "type": "wait_for_attached",
       "timeout": 30000,
       "state": "attached"
     }
   }
   ```

4. **Slow-loading content** - Elements that take time to render (images, charts, tables)
   ```json
   {
     "elementName": "data_table",
     "waitAction": {
       "type": "wait_for_visible",
       "timeout": 45000,
       "state": "visible"
     }
   }
   ```

### When to Use Locator Chaining

Use `locatorChain: "first"` when:

1. **Multiple elements match the same locator** - Common in lists, tables, or repeated UI patterns
   ```json
   {
     "elementName": "more_tabs_button",
     "locatorIdentifierType": "role",
     "locatorIdentifierValue": "button[name='More Tabs']",
     "locatorChain": "first"
   }
   ```

2. **Strict mode violations** - When Playwright throws "strict mode violation" errors
   ```json
   {
     "elementName": "patient_link",
     "locatorIdentifierType": "role",
     "locatorIdentifierValue": "link[name='${patient_name}']",
     "locatorChain": "first"
   }
   ```

3. **Dynamic content with duplicates** - Search results, filtered lists, or user-generated content
   ```json
   {
     "elementName": "search_result_item",
     "locatorIdentifierType": "css_selector",
     "locatorIdentifierValue": "[data-test='result-item']",
     "locatorChain": "first"
   }
   ```

### Best Practices

#### 1. Combine Wait Actions with Chaining for Robust Tests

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

**Why this works:**
- Wait ensures element is ready before interaction
- Chaining handles multiple matches gracefully
- Dynamic parameter allows reuse across different patients

#### 2. Use Appropriate Timeouts

- **Fast elements** (static content): `10000` ms
- **Normal elements** (AJAX): `30000` ms (default)
- **Slow elements** (heavy data, charts): `45000-60000` ms

```json
{
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 45000,
    "state": "visible"
  }
}
```

#### 3. Choose the Right Wait State

| State | When to Use |
|-------|-------------|
| `visible` | Element must be visible in viewport (most common) |
| `hidden` | Element must disappear (loading spinners, modals) |
| `attached` | Element exists in DOM but may not be visible |
| `detached` | Element must be removed from DOM |

#### 4. Dynamic Locators Best Practices

Always use `isDynamic: true` and `dynamicParameter` when:
- Locator contains `${variable}` placeholders
- Element text/attributes change based on data
- Reusing same element pattern with different values

```json
{
  "locatorIdentifierValue": "link[name='${patient_name}']",
  "isDynamic": true,
  "dynamicParameter": "patient_name"
}
```

### Common Use Cases

#### Use Case 1: Search Results with Multiple Matches

```json
{
  "elementName": "search_result_link",
  "elementType": "Link",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "link[name='${search_term}']",
  "elementActionMethods": "click",
  "locatorChain": "first",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  },
  "isDynamic": true,
  "dynamicParameter": "search_term"
}
```

#### Use Case 2: Loading Spinner That Must Disappear

```json
{
  "elementName": "loading_indicator",
  "elementType": "Div",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "[data-test='loading']",
  "elementActionMethods": "getText",
  "elementVerificationMethods": "verifyIsElementPresent",
  "waitAction": {
    "type": "wait_for_hidden",
    "timeout": 20000,
    "state": "hidden"
  }
}
```

#### Use Case 3: Modal Dialog That Appears After Action

```json
{
  "elementName": "confirmation_dialog",
  "elementType": "Div",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "[role='dialog']",
  "elementActionMethods": "getText",
  "elementVerificationMethods": "verifyIsElementPresent",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 10000,
    "state": "visible"
  }
}
```

#### Use Case 4: Multiple Buttons with Same Text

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

### Troubleshooting

#### Problem: Test fails with "strict mode violation"

**Solution:** Add `"locatorChain": "first"` to the element definition

```json
{
  "locatorChain": "first"
}
```

#### Problem: Element not found errors

**Solution:** Add wait action with appropriate timeout

```json
{
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  }
}
```

#### Problem: Dynamic locator not working

**Solution:** Ensure `isDynamic: true` and `dynamicParameter` are set correctly

```json
{
  "locatorIdentifierValue": "link[name='${patient_name}']",
  "isDynamic": true,
  "dynamicParameter": "patient_name"
}
```

## Salesforce-Specific Locator Guidelines

### Preferred Locator Types for Salesforce

**Priority Order:**
1. **Role-based** (`role|button[name='New']`) - Most stable, preferred for buttons, links, form fields
2. **CSS with has-text** (`css_selector|span:has-text('Accounts')`) - For headings and labels
3. **Text locators** (`text|Patient Card`) - For simple text content
4. **Data attributes** (`data-testid|...` or `css_selector|[data-test='...']`) - When available

**Avoid:**
- CSS classes (e.g., `.slds-button`) - Salesforce changes classes frequently
- XPath with positions (e.g., `//button[1]`) - Fragile, breaks when DOM order changes
- Complex CSS selectors - Too fragile for Salesforce's dynamic DOM

**See [Salesforce Locator Strategies](12-salesforce-locator-strategies.md) for detailed guidance.**

### Element-Based Wait Strategy

**⚠️ CRITICAL: Never use `networkidle` waits in Salesforce**

Salesforce Lightning has continuous background network activity. Always use element-based waits:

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

**Common wait patterns:**
- After navigation → Wait for page heading or key button
- After search → Wait for search results link
- After click → Wait for dialog heading or next page element
- After form submit → Wait for loading spinner to disappear (`wait_for_hidden`)

### Element Type to Action Methods Mapping

Use these methods based on what the element is (captured from snapshot):

| Element Type | Supported Action Methods |
|--------------|-------------------------|
| TextBox | getValue,clearText,setText,getAttribute |
| Button | click,doubleClick,getAttribute,getText |
| Link | click,getText |
| Image | doubleClick,click,getAttribute |
| CheckBox | check,unCheck,isChecked,getAttribute |
| RadioButton | selectRadioButton,isRadioButtonSelected,getAttribute |
| DropDown | selectByIndex,selectByValue,selectByText,getSelectedValue,getSelectedText |
| ComboBox | selectByIndex,selectByValue,selectByText,getAllSelectedValues,getAllSelectedTexts,deselectByIndex,deselectByValue,deselectByText,deselectAll |
| TextArea | getValue,clearText,setText |
| Label | getText |
| Div | click,getText,getAttribute |
| Iframe | switchToIframeByIndex,switchToIframeByElement,switchToParentFrame,switchToDefaultContent |

### Element Type to Verification Methods Mapping

Use these methods based on what the element is (captured from snapshot):

| Element Type | Supported Verification Methods |
|--------------|-------------------------------|
| TextBox | verifyElementValue,verifyIsElementPresent |
| Button | verifyElementText,verifyIsElementPresent |
| Link | verifyElementText,verifyIsElementPresent |
| Image | verifyIsElementPresent,verifyIsElementDisappeared |
| CheckBox | verifyIsElementPresent |
| RadioButton | verifyIsElementPresent |
| DropDown | verifyIsElementPresent |
| ComboBox | verifyIsElementPresent |
| TextArea | verifyElementValue,verifyIsElementPresent |
| Label | verifyElementAttribute,verifyElementText,verifyIsElementPresent |
| Div | verifyIsElementPresent |
| Iframe | verifyIsElementPresent |

### Element Type Prefixes for Generated Methods

| Element Type | Prefix |
|--------------|--------|
| TextBox | tb_ |
| Button | btn_ |
| Link | link_ |
| Image | img_ |
| CheckBox | chk_ |
| RadioButton | rbtn_ |
| DropDown | ddn_ |
| ComboBox | cmb_ |
| TextArea | ta_ |
| Label | lb_ |
| Div | div_ |
| Iframe | ifr_ |

---

## Page JSON Validation Rules

### CRITICAL: Validate Action and Verification Methods

Before creating or updating any page JSON, you MUST validate that `elementActionMethods` and `elementVerificationMethods` contain ONLY framework-supported methods for the specified `elementType`.

### Validation Process

You can use the **PageJsonManager** utility for automated validation:

```python
from collab.ui.utils.pom_generator.page_json_manager import PageJsonManager

manager = PageJsonManager('projects/my_project')
is_valid, errors = manager.validate_element(element)
if not is_valid:
    print(f"Validation errors: {errors}")
```

Or via CLI:
```bash
python collab/ui/utils/pom_generator/page_json_manager.py projects/my_project validate login_page.json
```

**Manual validation process:**

1. **Capture the element from the browser** using `mcp_playwright_browser_snapshot()`
2. **Identify the element type** from the snapshot (button, textbox, link, etc.)
3. **Determine the actual element attributes** (id, data-test, aria-label, etc.)
4. **Read the `elementType`** from the snapshot
5. **Look up the allowed methods** from the Element Type to Action/Verification Methods Mapping tables above
6. **Validate each method** in `elementActionMethods` and `elementVerificationMethods`
7. **REJECT any unsupported methods** - do not include methods not listed in the mapping tables
8. **Log a warning** if an invalid method was attempted

### Example Validation

```python
# CORRECT - TextBox with valid methods (captured from snapshot)
{
  "elementName": "username_field",
  "elementType": "TextBox",
  "elementActionMethods": "setValue,getValue,clearText,getAttribute",  # ✅ All valid for TextBox
  "elementVerificationMethods": "verifyIsElementPresent,verifyElementValue"  # ✅ All valid for TextBox
}

# INCORRECT - TextBox with invalid methods (will cause POM generation errors)
{
  "elementName": "username_field", 
  "elementType": "TextBox",
  "elementActionMethods": "click,setText,doubleClick",  # ❌ click and doubleClick are NOT valid for TextBox
  "elementVerificationMethods": "verifyElementText"  # ❌ verifyElementText is NOT valid for TextBox
}
```

### Method Name Normalization

The framework uses specific method names. Ensure exact naming:
- Use `setText` NOT `inputText`, `enterText`, or `type`
- Use `getValue` NOT `getText` (for TextBox/TextArea)
- Use `getText` NOT `getValue` (for Button/Link/Label/Div)
- Use `verifyElementValue` NOT `verifyValue` (for TextBox/TextArea)
- Use `verifyElementText` NOT `verifyText` (for Button/Link/Label)
