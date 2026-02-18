# Salesforce Locator Strategy

**Pre-requisite:** Load `.github/instructions/page-json-format.instructions.md` first for schema, element types, and validation rules. This file covers Salesforce-specific patterns only.

---

## Mandatory: XPath Only

For Salesforce, `locatorIdentifierType` MUST be `"xpath"`. NEVER use `"css_selector"` or `"role"`.

---

## CRITICAL WORKFLOW: Snapshot → Extract → Validate

**MANDATORY SEQUENCE** for creating every locator:

1. **TAKE SNAPSHOT** - Use `mcp_playwright_browser_snapshot()` on the actual page where the element exists
2. **FIND ELEMENT** - Locate the exact element in the snapshot output by searching for visible text, titles, or labels
3. **EXTRACT HTML** - Copy the complete HTML tag structure from the snapshot (including all attributes)
4. **BUILD XPATH** - Create XPath based on the actual HTML structure, not assumptions
5. **VERIFY TYPE** - Map the HTML tag/role to correct `elementType` using the table below
6. **TEST LOCATOR** - Before saving JSON, verify the XPath works using browser developer tools or `mcp_playwright_browser_evaluate()`

**NEVER:**
- Create locators from memory or assumptions
- Guess element tags based on visual appearance or test prompt language
- Skip snapshot verification
- Reuse locators from different pages without verification

---

## CRITICAL: Verify Element Type from DOM — Never Trust Test Prompts or Visual Appearance

**ALWAYS** determine `elementType` by inspecting the actual HTML tag in the page snapshot or DOM. **NEVER** assume the element type based on:
- What the test scenario calls it ("button", "dropdown", "link")
- What user prompt implies ("Click Delete button")
- Visual appearance (something that looks like a button might be a `<div>` or `<a>`)
- Element position or styling

### Why This Matters

Test prompts use casual language ("click the Delete button") but the real DOM element may be a completely different tag. Using the wrong `elementType` causes:
- Wrong prefix in `elementName` (e.g. `btn_` instead of `mnu_`)
- Wrong `elementActionMethods` (validation failure)
- Wrong generated POM method signatures

### Element Type Resolution Rules

**Step 1:** Take a snapshot or inspect the DOM for the target element.

**Step 2:** Map the actual HTML tag/role to the correct `elementType` using this table:

| Actual HTML Tag / Attribute | Correct `elementType` | Prefix | Example XPath |
|---|---|---|---|
| `<button>` | Button | `btn_` | `//button[@name='Save']` |
| `<div title="X">` (acting as button) | Div | `div_` | `//div[@title='New']` |
| `<div role="button">` | Button | `btn_` | `//div[@role='button' and @title='New']` |
| `<input type="text">`, `<input type="password">`, `<input>` (no type) | TextBox | `tb_` | `//input[@name='Name']` |
| `<a>` (anchor tag) | Link | `link_` | `//a[@title='Edge Communications']` |
| `<a role="menuitem">` | MenuItem | `mnu_` | `//a[@role='menuitem' and @title='Delete']` |
| `<div>` (generic container) | Div | `div_` | `//div[@data-aura-rendered-by]` |
| `<span>`, `<p>`, `<lightning-formatted-text>` (read-only text) | Label | `lb_` | `//span[text()='Stage']` |
| `<table>` | Grid | `grd_` | `//table[contains(@class,'slds-table')]` |
| `<select>` | DropDown | `dd_` | `//select[@name='Country']` |
| `<input type="checkbox">` | CheckBox | `chk_` | `//input[@type='checkbox']` |
| `<input type="radio">` | RadioButton | `rb_` | `//input[@type='radio']` |
| `<textarea>` | TextArea | `ta_` | `//textarea[@name='Description']` |
| `<button>` with combobox `aria-*` attributes | ComboBox | `cmb_` | `//button[@aria-label='Stage']` |
| `<lightning-base-combobox-item>`, `<li role="option">` | Option | `opt_` | `//lightning-base-combobox-item[@data-value='X']` |
| `<img>` | Image | `img_` | `//img[@alt='Profile']` |
| `<iframe>` | Iframe | `iframe_` | `//iframe[@title='Chat']` |

**Step 3:** If the tag is ambiguous (e.g. a `<div>` acting as a button), check for:
- `role="button"` → use **Button** (`btn_`)
- `role="menuitem"` → use **MenuItem** (`mnu_`)
- `role="link"` → use **Link** (`link_`)
- `role="tab"` → use **Tab** (`tab_`)
- `role="option"` → use **Option** (`opt_`)
- `role="checkbox"` → use **CheckBox** (`chk_`)
- `role="dialog"` → use **Dialog** (`dlg_`)

### Common Salesforce Mismatches

| Test Prompt Says | Actual DOM Element (from snapshot) | Correct Type | Correct Locator Example |
|---|---|---|---|
| "Click New button" | `<div title="New">New</div>` | **Div** (`div_`) | `//div[@title='New']` |
| "Click Delete button" | `<a role="menuitem">Delete</a>` | **MenuItem** (`mnu_`) | `//a[@role='menuitem' and @title='Delete']` |
| "Click Edit button" | `<a role="menuitem">Edit</a>` | **MenuItem** (`mnu_`) | `//a[@role='menuitem' and @title='Edit']` |
| "Click Save button" | `<button name="SaveEdit">` | **Button** (`btn_`) | `//button[@name='SaveEdit']` |
| "Click the opportunity link" | `<a data-refid="recordId">` | **Link** (`link_`) | `//a[@data-refid='recordId' and @title='${name}']` |
| "Enter value in dropdown" | `<button aria-label="Stage">` | **ComboBox** (`cmb_`) | `//button[@aria-label='Stage']` |
| "Select option" | `<lightning-base-combobox-item>` | **Option** (`opt_`) | `//lightning-base-combobox-item[@data-value='${value}']` |
| "Check the field label" | `<span>` or `<lightning-formatted-text>` | **Label** (`lb_`) | `//span[text()='Stage']` |
| "Click Show more actions button" | `<button title="Show more actions">` | **Button** (`btn_`) | `//button[@title='Show more actions']` |

### Enforcement

- **BEFORE** creating any locator entry, take a snapshot and confirm the HTML tag from it
- **SEARCH** the snapshot output for the element text, title, or label to find the exact HTML structure
- **COPY** the actual attributes from the snapshot (don't modify or assume)
- If you cannot find the element in the snapshot, navigate to that specific page state and take a fresh snapshot
- If the snapshot shows a different tag than what the test prompt implies, **always use the snapshot's tag**
- **LOG** when the actual type differs from prompt: e.g. `"New button" is <div title="New">, using Div not Button`
- **VERIFY** the locator works before saving JSON - use `mcp_playwright_browser_evaluate()` to test:
  ```javascript
  (page) => { return document.evaluate("//div[@title='New']", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue !== null }
  ```

---

## Salesforce XPath Patterns

### Buttons
```
//button[@name='SaveEdit']
//button[@name='Save' and contains(@class, 'slds-button')]
//button[.//span[contains(@class, 'slds-assistive-text') and contains(normalize-space(.), 'Show more actions')]]
```

### Input Fields
```
//input[@name='Name']
//input[@name='CloseDate']
```

### Links
```
//a[@title='Edge Communications']
```

### Labels
```
//label[contains(text(), 'Opportunity Name')]
```

### Menu Items
```
//a[@title='Edit' or .//span[text()='Edit']]
//a[.//span[normalize-space()='Delete'] and @role='menuitem']
```

### Grids / Tables
```
//table[contains(@class, 'slds-table')]
```

---

## ComboBox: 3-Element Pattern

Every Salesforce Lightning ComboBox needs exactly 3 locators:

```json
{
  "elementName": "cmb_stage",
  "elementType": "ComboBox",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//button[contains(@class, 'slds-combobox__input') and contains(@aria-label, 'Stage')]",
  "elementActionMethods": "click",
  "elementVerificationMethods": "",
  "locatorChain": "first",
  "isDynamic": false,
  "dynamicParameter": ""
},
{
  "elementName": "div_stage_listbox",
  "elementType": "Div",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//div[@role='listbox' and contains(@aria-label, 'Stage')]",
  "elementActionMethods": "getText",
  "elementVerificationMethods": "",
  "locatorChain": "first",
  "isDynamic": false,
  "dynamicParameter": ""
},
{
  "elementName": "opt_stage_value",
  "elementType": "Option",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//lightning-base-combobox-item[@data-value='${stage_value}']//span",
  "elementActionMethods": "click",
  "elementVerificationMethods": "",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "stage_value"
}
```

### Searchable ComboBox (4 Elements)

Add a TextBox for the search input:

```json
{
  "elementName": "cmb_account",
  "elementType": "ComboBox",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//button[contains(@class, 'slds-combobox__input') and contains(@aria-label, 'Account Name')]",
  "elementActionMethods": "click",
  "elementVerificationMethods": "",
  "locatorChain": "first",
  "isDynamic": false,
  "dynamicParameter": ""
},
{
  "elementName": "tb_account_search",
  "elementType": "TextBox",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//input[contains(@placeholder, 'Search Accounts')]",
  "elementActionMethods": "setText",
  "elementVerificationMethods": "",
  "locatorChain": "first",
  "isDynamic": false,
  "dynamicParameter": ""
},
{
  "elementName": "opt_account_value",
  "elementType": "Option",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//lightning-base-combobox-item[contains(@data-value, '${account_name}')]",
  "elementActionMethods": "click",
  "elementVerificationMethods": "",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "account_name"
}
```

Step definition pattern for searchable combobox:
```python
page_object.click_cmb_cmb_account()
page_object.input_text_tb_tb_account_search_slow(account_name, delay=100)
page.wait_for_timeout(1500)
page_object.click_opt_opt_account_value_dynamic(account_name)
```

---

## Inner Element Locator Strategy

Salesforce Lightning wraps text and values inside nested child elements. Always target the **innermost element that holds the text/value**, not the outer container.

### Detail Page Field Values

Fields on record detail pages follow this structure:
```html
<div class="slds-form-element">
  <span>Field Label</span>
  ...
  <lightning-formatted-text>Actual Value</lightning-formatted-text>
</div>
```

Target the inner `<lightning-formatted-text>`, `<a>`, or `<span>` — never the outer `<div>`:

```
//span[text()='Stage']/ancestor::div[contains(@class,'slds-form-element')]//lightning-formatted-text
//span[text()='Account Name']/ancestor::div[contains(@class,'slds-form-element')]//a
//span[text()='Amount']/ancestor::div[contains(@class,'slds-form-element')]//lightning-formatted-number
```

### Page Header / Record Name

```html
<h1 class="slds-page-header__title">
  <span>
    <span class="uiOutputText">Record Name</span>
  </span>
</h1>
```

Target the deepest `<span>`:
```
//h1[contains(@class,'slds-page-header__title')]//span[contains(@class,'uiOutputText')]
```

### Common Inner Element Targets

| Outer Container | Inner Target | XPath Suffix |
|---|---|---|
| `slds-form-element` (text field) | `lightning-formatted-text` | `//lightning-formatted-text` |
| `slds-form-element` (currency) | `lightning-formatted-number` | `//lightning-formatted-number` |
| `slds-form-element` (lookup/link) | `<a>` | `//a` |
| `slds-form-element` (date) | `lightning-formatted-text` | `//lightning-formatted-text` |
| `slds-form-element` (boolean) | `<img>` or `lightning-icon` | `//img` or `//lightning-icon` |
| Page header title | `span.uiOutputText` | `//span[contains(@class,'uiOutputText')]` |
| Toast message | `span.toastMessage` | `//span[contains(@class,'toastMessage')]` |

### Verification Rule

When creating a Label (`lb_`) locator for a detail page field, **always use the snapshot** to confirm which inner tag holds the displayed value. The pattern is:

```
//span[text()='<FieldLabel>']/ancestor::div[contains(@class,'slds-form-element')]//<innerTag>
```

Replace `<innerTag>` with what the snapshot shows (`lightning-formatted-text`, `a`, `lightning-formatted-number`, etc.).
