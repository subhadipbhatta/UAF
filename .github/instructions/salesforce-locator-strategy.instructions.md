# Salesforce Locator Strategy

**Pre-requisite:** Load `.github/instructions/page-json-format.instructions.md` first for schema, element types, and validation rules. This file covers Salesforce-specific patterns only.

---

## Mandatory: XPath Only

For Salesforce, `locatorIdentifierType` MUST be `"xpath"`. NEVER use `"css_selector"` or `"role"`.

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
