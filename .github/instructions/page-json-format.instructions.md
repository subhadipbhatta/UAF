# Page JSON Format

## File Location

```
src/projects/<your_project>/pagejsons_playwright/<PageName>.json
```

If file exists, add new locators to it. Do not touch existing locators.

---

## Schema

### Top-Level (5 required keys)

```json
{
  "pageName": "LoginPage",
  "operation": "create",
  "parentClassName": "NA",
  "childClassNames": "NA",
  "locators": []
}
```

### Each Locator (9 required keys)

```json
{
  "elementName": "btn_save",
  "elementType": "Button",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//button[@name='Save']",
  "elementActionMethods": "click",
  "elementVerificationMethods": "",
  "locatorChain": "first",
  "isDynamic": false,
  "dynamicParameter": ""
}
```

**Field rules:**
- `locatorIdentifierType` -- `"xpath"` for Salesforce (mandatory). Web apps may also use `"css_selector"`.
- `elementVerificationMethods` -- can be empty `""`.
- `locatorChain` -- `"first"` (single element) or `"all"` (multiple).
- `isDynamic` -- boolean `true`/`false`, not a string.
- `dynamicParameter` -- empty `""` when `isDynamic` is `false`.

Missing any key causes validation failure.

---

## Element Types, Prefixes, and Valid Action Methods

Only use types and methods from this table. Anything else fails validation.

| Element Type | Prefix | Valid Action Methods |
|---|---|---|
| TextBox | `tb_` | setText, getValue, clearText, getAttribute |
| Button | `btn_` | click, doubleClick, getAttribute, getText |
| Link | `link_` | click, getText |
| ComboBox | `cmb_` | click, selectOption, getSelectedOption, clearSelection, typeAndSelect |
| ListBox | `lst_` | click, selectOption, getSelectedOptions, clearSelection, getOptionsCount |
| Option | `opt_` | click, getText, isSelected |
| MenuItem | `mnu_` | click, getText, hover |
| Menu | `menu_` | click, getText, hover |
| CheckBox | `chk_` | check, unCheck, isChecked, getAttribute |
| RadioButton | `rb_` | selectRadioButton, isRadioButtonSelected, getAttribute |
| Label | `lb_` | getText |
| Div | `div_` | click, getText, getAttribute |
| Grid | `grd_` | click, getText, getRowCount, getCellValue, getColumnCount |
| GridCell | `cell_` | click, getText, doubleClick |
| Dialog | `dlg_` | getText, close, isOpen |
| Tab | `tab_` | click, getText, isSelected |
| DropDown | `dd_` | selectByIndex, selectByValue, selectByText, getSelectedValue, getSelectedText |
| TextArea | `ta_` | getValue, clearText, setText |
| Image | `img_` | doubleClick, click, getAttribute |
| Iframe | `iframe_` | switchToIframeByIndex, switchToIframeByElement, switchToParentFrame, switchToDefaultContent |
| Tree | `tree_` | click, expand, collapse, isExpanded |
| TreeItem | `titem_` | click, getText, expand, collapse, select, isExpanded |
| Slider | `slider_` | setValue, getValue, getAttribute |
| Spinner | `spinner_` | isVisible, waitForHidden |
| Alert | `alert_` | getText, accept, dismiss |
| Tooltip | `tooltip_` | getText, isVisible |
| TabPanel | `tpanel_` | getText, isVisible |

**Naming rule:** `{prefix}_{descriptive_snake_case}` -- e.g. `tb_username`, `btn_save`, `dd_country`.

---

## Dynamic Elements

When a locator contains a variable placeholder `${var}`, set `isDynamic: true` and `dynamicParameter` to the variable name.

```json
{
  "elementName": "link_item",
  "elementType": "Link",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//a[text()='${item_name}']",
  "elementActionMethods": "click,getText",
  "elementVerificationMethods": "",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "item_name"
}
```

- Do NOT add `_dynamic` to `elementName` -- the POM generator appends it automatically.
- Generated method: `click_link_link_item_dynamic(item_name)`
- Use only one `${variable}` per locator.

---

## Verification Methods

`elementVerificationMethods` can be empty or comma-separated from:

| Element Type | Valid Verification Methods |
|---|---|
| TextBox | verifyElementValue, verifyIsElementPresent |
| Button | verifyElementText, verifyIsElementPresent |
| Link | verifyElementText, verifyIsElementPresent |
| ComboBox | verifyIsElementPresent, verifySelectedOption, verifyOptionsCount |
| ListBox | verifyIsElementPresent, verifySelectedOption, verifyOptionsCount |
| Option | verifyIsElementPresent, verifyIsSelected |
| MenuItem | verifyIsElementPresent, verifyElementText |
| CheckBox | verifyIsElementPresent, verifyIsChecked |
| Label | verifyElementAttribute, verifyElementText, verifyIsElementPresent |
| Div | verifyIsElementPresent |
| Grid | verifyIsElementPresent, verifyRowCount |
| GridCell | verifyIsElementPresent, verifyElementText |
| Dialog | verifyIsElementPresent, verifyIsOpen |
| Tab | verifyIsElementPresent, verifyIsSelected, verifyElementText |

---

## Save Location

File name must match `pageName` value:
- `"pageName": "LoginPage"` -> `LoginPage.json`
- `"pageName": "NewOpportunityPage"` -> `NewOpportunityPage.json`
