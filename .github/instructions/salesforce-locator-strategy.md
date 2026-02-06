Please follow the steps below to create Page JSONs for Salesforce elements:

1. Identify the element in the page snapshot.
2. Identify the type of the element.
3. Identify the locator strategy to use for the element.
4. Create the Page JSON for the element.
5. Repeat the process for all elements in the page.
6. Save the Page JSONs to the `src/projects/<your_project>/pagejsons_playwright` directory.



## Salesforce Locator Strategies

### MANDATORY RULE: XPATH ONLY
**CRITICAL: All locators MUST use XPath:**
- ✅ `"locatorIdentifierType": "xpath"` (MANDATORY - Use for ALL elements)
- ❌ `"locatorIdentifierType": "css_selector"` (FORBIDDEN - NEVER USE)
- ❌ `"locatorIdentifierType": "role"` (FORBIDDEN - NEVER USE)

### XPath Patterns for Salesforce Elements

#### Buttons
```json
{
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//button[@name='Save' and contains(@class, 'slds-button')]"
}
```

#### Input Fields
```json
{
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//input[@name='OpportunityName']"
}
```

#### ComboBox Trigger
```json
{
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//button[contains(@class, 'slds-combobox__input') and @aria-label='Stage']"
}
```

#### Menu Items with Nested Text
```json
{
  "elementName": "mnu_delete_menuitem",
  "elementType": "MenuItem",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//a[.//span[normalize-space()='Delete'] and @role='menuitem']",
  "elementActionMethods": "click",
  "locatorChain": "first"
}
```

#### Buttons with Assistive Text
```json
{
  "elementName": "btn_show_more_actions",
  "elementType": "Button",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//button[.//span[contains(@class, 'slds-assistive-text') and contains(normalize-space(.), 'Show more actions')]]",
  "elementActionMethods": "click",
  "locatorChain": "first"
}
```

#### Dynamic Elements
```json
{
  "elementName": "mnu_action_item",
  "elementType": "MenuItem",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//a[.//span[normalize-space()='${action_name}'] and @role='menuitem']",
  "elementActionMethods": "click",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "action_name"
}
```

#### Links
```json
{
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//a[@title='Edge Communications']"
}
```

#### Labels
```json
{
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//label[contains(text(), 'Opportunity Name')]"
}
```

### Element-Specific XPath Patterns

**ComboBox:**
```json
{
  "elementName": "status_combobox",
  "elementType": "ComboBox",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//button[contains(@class, 'slds-combobox__input') and @aria-label='Status']",
  "elementActionMethods": "click,selectOption",
  "locatorChain": "first"
}
```

**ListBox:**
```json
{
  "elementName": "status_listbox",
  "elementType": "Div",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//div[@role='listbox' and @aria-label='Status']",
  "elementActionMethods": "getText",
  "locatorChain": "first"
}
```

**Option:**
```json
{
  "elementName": "status_option",
  "elementType": "Option",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//lightning-base-combobox-item[@data-value='${option_value}']",
  "elementActionMethods": "click",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "option_value"
}
```

**MenuItem:**
```json
{
  "elementName": "edit_menu_item",
  "elementType": "MenuItem",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//a[@title='Edit' or .//span[text()='Edit']]",
  "elementActionMethods": "click",
  "locatorChain": "first"
}
```

**Grid:**
```json
{
  "elementName": "records_grid",
  "elementType": "Grid",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//table[contains(@class, 'slds-table')]",
  "elementActionMethods": "getRowCount",
  "locatorChain": "first"
}
```

## Salesforce Lightning ComboBox Handling (CRITICAL)

### Solution: 3-Element Pattern

For EVERY ComboBox field, create THREE separate XPath elements:

#### 1. ComboBox Button
```json
{
  "elementName": "cmb_stage",
  "elementType": "ComboBox",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//button[contains(@class, 'slds-combobox__input') and @aria-label='Stage']",
  "elementActionMethods": "click,selectOption",
  "locatorChain": "first"
}
```

#### 2. ListBox Container
```json
{
  "elementName": "div_stage_listbox",
  "elementType": "Div",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//div[@role='listbox' and @aria-label='Stage']",
  "elementActionMethods": "getText",
  "locatorChain": "first"
}
```

#### 3. Option Element (Dynamic)
```json
{
  "elementName": "opt_stage_value",
  "elementType": "Option",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//lightning-base-combobox-item[@data-value='${stage_value}']//span",
  "elementActionMethods": "click",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "stage_value"
}
```

### Searchable ComboBoxes

For searchable fields (Account Name, etc.), add input element:

```json
{
  "elementName": "tb_account_search",
  "elementType": "TextBox",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//input[contains(@placeholder, 'Search')]",
  "elementActionMethods": "setText",
  "locatorChain": "first"
}
```

**CRITICAL: Test Code Generation Pattern Using Page JSON**

When generating test step definitions for searchable comboboxes, use Page JSON elements:

**Required Page JSON Elements:**
```json
{
  "locators": [
    {
      "elementName": "cmb_account",
      "elementType": "ComboBox",
      "locatorIdentifierType": "xpath",
      "locatorIdentifierValue": "//button[contains(@class, 'slds-combobox__input') and @aria-label='Account Name']",
      "elementActionMethods": "click",
      "locatorChain": "first"
    },
    {
      "elementName": "tb_account_search",
      "elementType": "TextBox",
      "locatorIdentifierType": "xpath",
      "locatorIdentifierValue": "//input[contains(@placeholder, 'Search Accounts')]",
      "elementActionMethods": "setText",
      "locatorChain": "first"
    },
    {
      "elementName": "opt_account_value",
      "elementType": "Option",
      "locatorIdentifierType": "xpath",
      "locatorIdentifierValue": "//lightning-base-combobox-item[contains(@data-value, '${account_name}')]",
      "elementActionMethods": "click",
      "locatorChain": "first",
      "isDynamic": true,
      "dynamicParameter": "account_name"
    }
  ]
}
```

**Step Definition Using Page Object Methods:**
```python
@when(parsers.parse('I select account "{account_name}"'))
def select_account(page, new_opportunity_page, account_name):
    """Select account from searchable combobox using Page Object"""
    logger.info(f"Selecting account: {account_name}")
    
    # Step 1: Click combobox button
    new_opportunity_page.click_cmb_cmb_account()
    
    # Step 2: Type slowly in search input to trigger autocomplete
    new_opportunity_page.input_text_tb_tb_account_search_slow(account_name, delay=100)
    page.wait_for_timeout(1500)  # Allow dropdown to populate
    
    # Step 3: Click the matching option using dynamic method
    new_opportunity_page.click_opt_opt_account_value_dynamic(account_name)
    logger.info(f"Account selected: {account_name}")
```

**Key Points for Code Generation:**
1. **Always define 3 Page JSON elements** - ComboBox button, search TextBox, dynamic Option
2. **Use Page Object methods** - Call generated methods like `click_cmb_account()`
3. **For searchable fields** - Use slow typing with delay=100 parameter
4. **Always wait 1000-1500ms after typing** - Allows dropdown to populate
5. **Use dynamic methods for options** - Call `click_opt_value_dynamic(parameter_value)`

### Testing During Automation Phase

When in Phase 2 (Browse & Capture):
1. **Test combobox opening**: Click button and verify listbox appears
2. **Inspect dropdown HTML**: Take snapshot with dropdown open to see actual option structure
3. **Test selection**: Click option and verify it works
4. **Adjust selectors**: If option click fails, try alternative strategies above
5. **Add waits**: Insert `page.wait_for_timeout(500)` if dropdown animations cause issues

### Debugging Failed ComboBox Selections

If selection fails during automation:
1. Take snapshot with dropdown open
2. Inspect actual HTML structure to verify XPath
3. Update Page JSON with correct XPath if element not found
4. Regenerate POM classes after Page JSON changes
5. Add explicit waits in step definitions if timing issues occur

### Mandatory Rules

✅ **ALWAYS use XPath locators**
✅ **ALWAYS create 3 elements** for each ComboBox field
✅ **ALWAYS make locators SPECIFIC** with aria-label or name attributes
✅ **ALWAYS make options dynamic** with isDynamic: true

❌ **NEVER use css_selector or role-based locators**
❌ **NEVER use generic XPath** without specific attributes

### LOCATOR STRATEGY SUMMARY (CRITICAL)

**MANDATORY APPROACH - XPATH ONLY:**
```json
{
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//button[@name='Save' and contains(@class, 'slds-button')]"
}
```

**FORBIDDEN:**
- ❌ `"locatorIdentifierType": "css_selector"` - NEVER USE
- ❌ `"locatorIdentifierType": "role"` - NEVER USE

## Page JSON Schema

### Structure
```json
{
  "pageName": "PageName",
  "operation": "create",
  "parentClassName": "NA",
  "childClassNames": "NA",
  "locators": [
    {
      "elementName": "element_name_snake_case",
      "elementType": "Button|TextBox|Link|ComboBox|ListBox|Option|MenuItem|Div|Label",
      "locatorIdentifierType": "xpath",
      "locatorIdentifierValue": "//button[@name='Save']",
      "elementActionMethods": "click",
      "locatorChain": "first",
      "isDynamic": false,
      "dynamicParameter": ""
    }
  ]
}
```

### Element Type → Action Methods
| Type | Actions |
|------|---------|
| TextBox | setText,getValue,clearText |
| Button | click,doubleClick,getText |
| Link | click,getText |
| ComboBox | click,selectOption,getSelectedOption,typeAndSelect |
| ListBox | click,selectOption,getSelectedOptions |
| Option | click,getText,isSelected |
| MenuItem | click,getText,hover |
| Menu | click,getText,hover |
| Tab | click,getText,isSelected |
| Dialog | getText,close,isOpen |
| Grid | click,getText,getRowCount,getCellValue |
| GridCell | click,getText,doubleClick |
| Tree | click,expand,collapse,isExpanded |
| TreeItem | click,getText,expand,collapse,select |
| CheckBox | check,unCheck,isChecked |
| Label | getText |
| Div | click,getText |

### Element Naming Prefixes
| Type | Prefix | Example |
|------|--------|---------|
| TextBox | tb_ | tb_username |
| Button | btn_ | btn_submit |
| Link | link_ | link_home |
| ComboBox | cmb_ | cmb_status |
| ListBox | lst_ | lst_items |
| Option | opt_ | opt_value |
| MenuItem | mnu_ | mnu_edit |
| Menu | menu_ | menu_main |
| Tab | tab_ | tab_details |
| Dialog | dlg_ | dlg_confirm |
| Grid | grd_ | grd_data |
| GridCell | cell_ | cell_name |
| Tree | tree_ | tree_nav |
| TreeItem | titem_ | titem_folder |
| CheckBox | chk_ | chk_agree |
| Label | lb_ | lb_title |
| Div | div_ | div_container |

### Wait Action Types
| Type | Use Case |
|------|----------|
| wait_for_visible | Element must be visible |
| wait_for_hidden | Element must disappear |
| wait_for_attached | Element in DOM |
| wait_for_detached | Element removed |

### Dynamic Elements
When `isDynamic: true`, the POM generator adds `_dynamic` suffix automatically.

**DO NOT include `_dynamic` in elementName:**
```json
{
  "elementName": "account_link",
  "isDynamic": true,
  "dynamicParameter": "account_name"
}
```
Generated method: `click_link_account_link_dynamic(account_name)`
