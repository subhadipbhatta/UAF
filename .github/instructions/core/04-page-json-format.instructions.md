---
applyTo: src/projects/**/pagejsons_playwright/**/*.json
---

# Page JSON Format

## ⚠️ NO COPYING FROM OTHER PROJECTS

**Page JSONs MUST be created fresh for each project from live DOM inspection.**

| ❌ NEVER | ✅ ALWAYS |
|----------|----------|
| Copy Page JSON from other project | Browse target app with MCP |
| Reuse locators from similar project | Capture `browser_snapshot()` |
| Use existing JSON as template | Create JSON from actual elements |

**Locators are app-specific. Copied artifacts WILL fail.**

---

## Standard Format
```json
[{
  "pageName": "PageName",
  "operation": "create",
  "parentClassName": "NA",
  "childClassNames": "NA",
  "locators": [
    {
      "elementName": "element_name_snake_case",
      "elementType": "Button|TextBox|Link|DropDown|CheckBox|RadioButton|Label|Div|TextArea|ComboBox|ListBox|Option|MenuItem|Menu|Tab|TabPanel|Dialog|Grid|GridCell|Tree|TreeItem|Slider|Spinner|Alert|Tooltip|Image|Iframe",
      "locatorIdentifierType": "role|css_selector|id|text|data-testid|testid|name|class_name|tag_name|xpath|link_text|partial_link_text|shadow|pierce",
      "locatorIdentifierValue": "actual_selector",
      "elementActionMethods": "click,setText,getValue",
      "elementVerificationMethods": "verifyIsElementPresent,verifyElementText",
      "locatorChain": "first",
      "waitAction": {"type": "wait_for_visible", "timeout": 30000, "state": "visible"},
      "isDynamic": false,
      "dynamicParameter": ""
    }
  ]
}]
```

## Element Type → Action Methods
| Type | Actions |
|------|---------|
| TextBox | setText,getValue,clearText,getAttribute |
| Button | click,doubleClick,getText,getAttribute |
| Link | click,getText |
| DropDown | selectByIndex,selectByValue,selectByText,getSelectedValue,getSelectedText |
| CheckBox | check,unCheck,isChecked,getAttribute |
| RadioButton | selectRadioButton,isRadioButtonSelected,getAttribute |
| ComboBox | click,selectOption,getSelectedOption,clearSelection,typeAndSelect,selectByIndex,selectByValue,selectByText,getAllSelectedValues,getAllSelectedTexts,deselectByIndex,deselectByValue,deselectByText,deselectAll |
| ListBox | click,selectOption,getSelectedOptions,clearSelection,getOptionsCount |
| Option | click,getText,isSelected |
| MenuItem | click,getText,hover |
| Menu | click,getText,hover |
| Tab | click,getText,isSelected |
| TabPanel | getText,isVisible |
| Dialog | getText,close,isOpen |
| Grid | click,getText,getRowCount,getCellValue,getColumnCount |
| GridCell | click,getText,doubleClick |
| Tree | click,expand,collapse,isExpanded |
| TreeItem | click,getText,expand,collapse,select,isExpanded |
| Slider | setValue,getValue,getAttribute |
| Spinner | isVisible,waitForHidden |
| Alert | getText,accept,dismiss |
| Tooltip | getText,isVisible |
| Label | getText |
| Div | click,getText,getAttribute |
| TextArea | setValue,getValue,clearText |
| Image | click,doubleClick,getAttribute |
| Iframe | switchToIframeByIndex,switchToIframeByElement,switchToParentFrame,switchToDefaultContent |

## Element Type → Verification Methods
| Type | Verifications |
|------|---------------|
| TextBox | verifyElementValue,verifyIsElementPresent |
| TextArea | verifyElementValue,verifyIsElementPresent |
| Button | verifyElementText,verifyIsElementPresent |
| Link | verifyElementText,verifyIsElementPresent |
| MenuItem | verifyElementText,verifyIsElementPresent |
| Menu | verifyElementText,verifyIsElementPresent |
| DropDown | verifySelectedOption,verifyIsElementPresent |
| Label | verifyElementAttribute,verifyElementText,verifyIsElementPresent |
| ComboBox | verifySelectedOption,verifyIsElementPresent,verifyOptionsCount |
| ListBox | verifySelectedOption,verifyIsElementPresent,verifyOptionsCount |
| Option | verifyIsSelected,verifyIsElementPresent |
| Tab | verifyIsSelected,verifyElementText,verifyIsElementPresent |
| TabPanel | verifyIsVisible,verifyIsElementPresent |
| Dialog | verifyIsOpen,verifyIsElementPresent |
| Grid | verifyRowCount,verifyIsElementPresent |
| GridCell | verifyElementText,verifyIsElementPresent |
| Tree | verifyIsExpanded,verifyIsElementPresent |
| TreeItem | verifyIsExpanded,verifyIsSelected,verifyIsElementPresent |
| CheckBox | verifyIsChecked,verifyIsElementPresent |
| RadioButton | verifyIsChecked,verifyIsElementPresent |
| Slider | verifyElementValue,verifyIsElementPresent |
| Spinner | verifyIsVisible,verifyIsHidden,verifyIsElementPresent |
| Alert | verifyElementText,verifyIsElementPresent |
| Tooltip | verifyElementText,verifyIsVisible,verifyIsElementPresent |
| Image | verifyIsElementPresent,verifyIsElementDisappeared |
| Div | verifyIsElementPresent |
| Iframe | verifyIsElementPresent |

## Element Prefixes
| Type | Prefix | Example |
|------|--------|---------|
| TextBox | tb_ | `tb_username` |
| Button | btn_ | `btn_submit` |
| Link | link_ | `link_home` |
| DropDown | ddn_ | `ddn_country` |
| CheckBox | chk_ | `chk_agree` |
| RadioButton | rbtn_ | `rbtn_option1` |
| ComboBox | cmb_ | `cmb_status` |
| ListBox | lst_ | `lst_items` |
| Option | opt_ | `opt_value` |
| MenuItem | mnu_ | `mnu_file` |
| Menu | menu_ | `menu_main` |
| Tab | tab_ | `tab_details` |
| TabPanel | tpnl_ | `tpnl_content` |
| Dialog | dlg_ | `dlg_confirm` |
| Grid | grd_ | `grd_data` |
| GridCell | cell_ | `cell_name` |
| Tree | tree_ | `tree_nav` |
| TreeItem | titem_ | `titem_folder` |
| Slider | sld_ | `sld_volume` |
| Spinner | spn_ | `spn_loading` |
| Alert | alrt_ | `alrt_error` |
| Tooltip | tip_ | `tip_help` |
| Label | lb_ | `lb_title` |
| Div | div_ | `div_container` |
| TextArea | ta_ | `ta_description` |
| Image | img_ | `img_logo` |
| Iframe | ifr_ | `ifr_embed` |

## Locator Identifier Types (All Supported)
| Type | Description | Example Value |
|------|-------------|---------------|
| role | ARIA role selector | `button[name='Save']` |
| css_selector | CSS selector | `button.slds-button` |
| id | Element ID | `loginBtn` |
| text | Text content (exact) | `Submit` |
| data-testid | Data-testid attribute | `submit-button` |
| testid | Alias for data-testid | `submit-button` |
| name | Name attribute | `username` |
| class_name | CSS class name | `slds-button` |
| tag_name | HTML tag name | `button` |
| xpath | XPath expression | `//button[@type='submit']` |
| link_text | Exact link text | `Home` |
| partial_link_text | Partial link text | `Learn more` |
| shadow | Shadow DOM selector | `host >> element` |
| pierce | CSS piercing selector | `::shadow .inner` |

## Role-Based Locator Patterns
| Role | Use For | Example |
|------|---------|---------|
| button | Buttons, icon buttons | `button[name='Save']` |
| link | Hyperlinks, navigation | `link[name='Home']` |
| textbox | Text inputs, search | `textbox[name='Username']` |
| combobox | Dropdowns, autocomplete | `combobox[name='Status']` |
| listbox | Selection lists | `listbox[name='Options']` |
| option | Items in listbox/combobox | `option[name='Active']` |
| menuitem | Menu options | `menuitem[name='Edit']` |
| menu | Dropdown menus | `menu[name='File']` |
| menubar | Navigation menu bars | `menubar` |
| tab | Tab navigation items | `tab[name='Details']` |
| tabpanel | Tab content panels | `tabpanel[name='Settings']` |
| dialog | Modal dialogs, popups | `dialog[name='Confirm']` |
| alertdialog | Alert modals | `alertdialog` |
| grid | Data grids, tables | `grid` |
| gridcell | Cells within grids | `gridcell` |
| row | Table/grid rows | `row` |
| rowheader | Row header cells | `rowheader` |
| columnheader | Column header cells | `columnheader` |
| tree | Tree view containers | `tree` |
| treeitem | Items in tree views | `treeitem[name='Folder']` |
| checkbox | Checkboxes, toggles | `checkbox[name='Accept']` |
| radio | Radio buttons | `radio[name='Option A']` |
| slider | Range sliders | `slider[name='Volume']` |
| spinbutton | Number inputs | `spinbutton[name='Quantity']` |
| searchbox | Search input fields | `searchbox` |
| progressbar | Progress indicators | `progressbar` |
| status | Status messages | `status` |
| tooltip | Tooltip elements | `tooltip` |

## Wait Action Types
| Type | Use Case |
|------|----------|
| wait_for_visible | Element must be visible |
| wait_for_hidden | Element must disappear |
| wait_for_attached | Element in DOM |
| wait_for_detached | Element removed |

## Locator Chain
- `"first"` - Select first match (use when multiple elements)
- `"last"` - Select last match

## Dynamic Elements (CRITICAL)

### Naming Convention
When using `isDynamic: true`, the generated method name will have `_dynamic` appended AUTOMATICALLY.

**⚠️ WARNING: If your `elementName` already contains `_dynamic`, the generated method will have `_dynamic_dynamic`**

### Example: Correct Pattern
```json
{
  "elementName": "account_link",  // ✅ No _dynamic in name
  "locatorIdentifierValue": "link[name='${account_name}']",
  "isDynamic": true,
  "dynamicParameter": "account_name"
}
```
**Generated method:** `click_link_account_link_dynamic(account_name)`

### Example: Double _dynamic (Common Mistake)
```json
{
  "elementName": "account_link_dynamic",  // ❌ _dynamic in name
  "locatorIdentifierValue": "link[name='${account_name}']",
  "isDynamic": true,
  "dynamicParameter": "account_name"
}
```
**Generated method:** `click_link_account_link_dynamic_dynamic(account_name)`

### Best Practice
- **DO NOT** include `_dynamic` in `elementName`
- The POM generator adds `_dynamic` suffix automatically when `isDynamic: true`
- If you must include `_dynamic` in the name, remember to use double `_dynamic_dynamic` in step definitions

### Step Definition Usage
```python
# For elementName: "account_link" with isDynamic: true
accounts_page.click_link_account_link_dynamic("John Doe")

# For elementName: "account_link_dynamic" with isDynamic: true  
accounts_page.click_link_account_link_dynamic_dynamic("John Doe")  # Note: double _dynamic
```
