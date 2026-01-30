# Page JSON Format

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
      "elementType": "Button|TextBox|Link|DropDown|CheckBox|RadioButton|Label|Div|TextArea|ComboBox|ListBox|Option|MenuItem|Tab|Dialog|Grid|TreeItem",
      "locatorIdentifierType": "role|css_selector|id|text|data-testid",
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
| DropDown | selectByIndex,selectByValue,selectByText,getSelectedValue |
| CheckBox | check,unCheck,isChecked |
| RadioButton | selectRadioButton,isRadioButtonSelected |
| ComboBox | click,selectOption,getSelectedOption,clearSelection,typeAndSelect |
| ListBox | click,selectOption,getSelectedOptions,clearSelection |
| Option | click,getText,isSelected |
| MenuItem | click,getText,hover |
| Menu | click,getText,hover |
| Tab | click,getText,isSelected |
| TabPanel | getText,isVisible |
| Dialog | getText,close,isOpen |
| Grid | click,getText,getRowCount,getCellValue |
| GridCell | click,getText,doubleClick |
| Tree | click,expand,collapse,isExpanded |
| TreeItem | click,getText,expand,collapse,select |
| Slider | setValue,getValue,getAttribute |
| Spinner | isVisible,waitForHidden |
| Alert | getText,accept,dismiss |
| Tooltip | getText,isVisible |
| Label | getText |
| Div | click,getText,getAttribute |
| TextArea | setText,getValue,clearText |
| Iframe | switchToIframe,switchToParent |

## Element Type → Verification Methods
| Type | Verifications |
|------|---------------|
| TextBox/TextArea | verifyElementValue,verifyIsElementPresent |
| Button/Link/MenuItem | verifyElementText,verifyIsElementPresent |
| Label | verifyElementAttribute,verifyElementText,verifyIsElementPresent |
| ComboBox/ListBox | verifySelectedOption,verifyIsElementPresent,verifyOptionsCount |
| Option | verifyIsSelected,verifyIsElementPresent |
| Tab | verifyIsSelected,verifyElementText,verifyIsElementPresent |
| Dialog | verifyIsOpen,verifyIsElementPresent |
| Grid | verifyRowCount,verifyIsElementPresent |
| CheckBox/RadioButton | verifyIsChecked,verifyIsElementPresent |
| Spinner | verifyIsVisible,verifyIsHidden |
| Others | verifyIsElementPresent |

## Element Prefixes
| Type | Prefix |
|------|--------|
| TextBox | tb_ |
| Button | btn_ |
| Link | link_ |
| DropDown | ddn_ |
| CheckBox | chk_ |
| RadioButton | rbtn_ |
| ComboBox | cmb_ |
| ListBox | lst_ |
| Option | opt_ |
| MenuItem | mnu_ |
| Menu | menu_ |
| Tab | tab_ |
| TabPanel | tpnl_ |
| Dialog | dlg_ |
| Grid | grd_ |
| GridCell | cell_ |
| Tree | tree_ |
| TreeItem | titem_ |
| Slider | sld_ |
| Spinner | spn_ |
| Alert | alrt_ |
| Tooltip | tip_ |
| Label | lb_ |
| Div | div_ |
| TextArea | ta_ |
| Iframe | ifr_ |

## Role-Based Locator Types
| Role | Use For |
|------|---------|
| button | Buttons, icon buttons |
| link | Hyperlinks, navigation links |
| textbox | Text inputs, search boxes |
| combobox | Dropdowns, autocomplete fields |
| listbox | Selection lists, multi-select |
| option | Items within listbox/combobox |
| menuitem | Menu options, context menu items |
| menu | Dropdown menus, context menus |
| menubar | Navigation menu bars |
| tab | Tab navigation items |
| tabpanel | Tab content panels |
| dialog | Modal dialogs, popups |
| alertdialog | Alert modals |
| grid | Data grids, tables |
| gridcell | Cells within grids |
| row | Table/grid rows |
| rowheader | Row header cells |
| columnheader | Column header cells |
| tree | Tree view containers |
| treeitem | Items in tree views |
| checkbox | Checkboxes, toggle switches |
| radio | Radio buttons |
| slider | Range sliders |
| spinbutton | Number inputs with up/down |
| searchbox | Search input fields |
| progressbar | Progress indicators |
| status | Status messages |
| tooltip | Tooltip elements |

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
