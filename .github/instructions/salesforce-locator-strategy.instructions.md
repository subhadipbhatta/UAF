# Salesforce Locator Strategy

**Pre-requisite:** Load `.github/instructions/page-json-format.instructions.md` first for schema, element types, and validation rules. This file covers Salesforce-specific patterns only.

---

## Mandatory: XPath Only

For Salesforce, `locatorIdentifierType` MUST be `"xpath"`. NEVER use `"css_selector"` or `"role"`.

---

**DOM Verification:** See `.github/instructions/dom-element-verification.instructions.md` for mandatory snapshot → verify → test workflow before creating any locator.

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

Every Salesforce Lightning ComboBox needs exactly 3 locators.

The option element is `lightning-base-combobox-item` with a `data-value` attribute:
For example, Stage field uses a regular combobox. The option element is `lightning-base-combobox-item` with a `data-value` attribute:
```html
<lightning-base-combobox-item data-value="Proposal/Price Quote" role="option">
  <span title="Proposal/Price Quote">Proposal/Price Quote</span>
</lightning-base-combobox-item>
```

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
  "locatorIdentifierValue": "//lightning-base-combobox-item[@data-value='${stage_value}']",
  "elementActionMethods": "click",
  "elementVerificationMethods": "",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "stage_value",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 10000,
    "state": "visible"
  }
}
```

> **IMPORTANT:** Regular combobox options use `lightning-base-combobox-item[@data-value]`. Searchable combobox results use `lightning-base-combobox-formatted-text[@title]`. These are **different elements** — always verify from a live snapshot.

> **Default wait for combobox options:** Always add `waitAction` with `wait_for_visible` and `timeout: 10000` to Option elements in combobox patterns. This ensures the dropdown is fully rendered before selecting.

### Searchable ComboBox (3 Elements — Live Verified)

Searchable comboboxes use **character-wise typing** via `input_text_slow` (`press_sequentially`). After typing, the result element to **select** is `lightning-base-combobox-formatted-text` with a `title` attribute.

Actual Salesforce DOM for a searchable combobox result:
For example, Account field uses a searchable combobox. The option element is `lightning-base-combobox-formatted-text` with a `title` attribute:
```html
<lightning-base-combobox-formatted-text title="Edge Communications">
  <strong>Edg</strong>e Communications
</lightning-base-combobox-formatted-text>
```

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
  "elementName": "tb_search_account",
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
  "locatorIdentifierValue": "//lightning-base-combobox-formatted-text[@title='${account_name}']",
  "elementActionMethods": "click",
  "elementVerificationMethods": "",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "account_name",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 10000,
    "state": "visible"
  }
}
```

Step definition pattern for searchable combobox — type slowly, wait, then select `lightning-base-combobox-formatted-text[@title]`:
```python
page_object.click_cmb_cmb_account()                                    # Opens combobox
page_object.input_text_tb_tb_search_account_slow(account_name, delay=100)  # Types character by character
page.wait_for_timeout(5000)                                            # Wait for search results
page_object.click_opt_opt_account_value_dynamic(account_name)           # Select from results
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
