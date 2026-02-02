---
applyTo: src/projects/**/pagejsons_playwright/**/*.json
exclude: src/projects/salesforce*/**
---

# Web Page JSON Creation

## ⚠️ NO COPYING FROM OTHER PROJECTS

**NEVER copy Page JSONs or locators from other projects.**

| ❌ FORBIDDEN | ✅ REQUIRED |
|--------------|-------------|
| Copy `login_page.json` from project_A | Browse target app's login page |
| Reuse locators from similar project | Capture DOM snapshot |
| Use existing JSON as template | Create JSON from live elements |

**Each Page JSON MUST originate from `browser_snapshot()` of the target application.**

---

## Page JSON Rules
1. ONLY create JSON for pages actually visited
2. Elements MUST come from `browser_snapshot()` output - **NO EXCEPTIONS**
3. Validate methods against element type
4. Add `waitAction` for dynamic elements
5. Add `locatorChain: "first"` when multiple matches

## Common Web Patterns

### Login Page
```json
{
  "pageName": "LoginPage",
  "locators": [
    {
      "elementName": "username_field",
      "elementType": "TextBox",
      "locatorIdentifierType": "css_selector",
      "locatorIdentifierValue": "[data-test='username']",
      "elementActionMethods": "setText,getValue,clearText",
      "elementVerificationMethods": "verifyIsElementPresent,verifyElementValue"
    },
    {
      "elementName": "password_field",
      "elementType": "TextBox",
      "locatorIdentifierType": "css_selector",
      "locatorIdentifierValue": "[data-test='password']",
      "elementActionMethods": "setText,getValue,clearText",
      "elementVerificationMethods": "verifyIsElementPresent"
    },
    {
      "elementName": "login_button",
      "elementType": "Button",
      "locatorIdentifierType": "css_selector",
      "locatorIdentifierValue": "[data-test='login-button']",
      "elementActionMethods": "click",
      "elementVerificationMethods": "verifyIsElementPresent"
    }
  ]
}
```

### Search with Results
```json
{
  "elementName": "search_input",
  "elementType": "TextBox",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "searchbox[name='Search']",
  "elementActionMethods": "setText,clearText"
},
{
  "elementName": "search_result",
  "elementType": "Link",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "link[name='${search_term}']",
  "elementActionMethods": "click",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 30000, "state": "visible"},
  "isDynamic": true,
  "dynamicParameter": "search_term"
}
```

### Loading Spinner
```json
{
  "elementName": "loading_spinner",
  "elementType": "Div",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "[data-test='loading']",
  "waitAction": {"type": "wait_for_hidden", "timeout": 20000, "state": "hidden"}
}
```

## ComboBox & Dropdown Patterns

### Standard ComboBox
```json
{
  "elementName": "country_combobox",
  "elementType": "ComboBox",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "combobox[name='Country']",
  "elementActionMethods": "click,selectOption,getSelectedOption",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

### ListBox (Options Container)
```json
{
  "elementName": "dropdown_listbox",
  "elementType": "ListBox",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "listbox",
  "elementActionMethods": "getSelectedOptions",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

### Option Selection
```json
{
  "elementName": "dropdown_option",
  "elementType": "Option",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "option[name='${option_value}']",
  "elementActionMethods": "click",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "option_value",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

### Select Element (HTML)
```json
{
  "elementName": "state_dropdown",
  "elementType": "DropDown",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "select[name='state']",
  "elementActionMethods": "selectByText,selectByValue,getSelectedValue"
}
```

## Menu & MenuItem Patterns

### Navigation Menu
```json
{
  "elementName": "main_menu",
  "elementType": "Menu",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "menu",
  "elementActionMethods": "click",
  "locatorChain": "first"
}
```

### Menu Item
```json
{
  "elementName": "settings_menu_item",
  "elementType": "MenuItem",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "menuitem[name='Settings']",
  "elementActionMethods": "click",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

### Dynamic Menu Item
```json
{
  "elementName": "menu_item_dynamic",
  "elementType": "MenuItem",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "menuitem[name='${item_name}']",
  "elementActionMethods": "click",
  "isDynamic": true,
  "dynamicParameter": "item_name"
}
```

## Tab Patterns

### Tab Navigation
```json
{
  "elementName": "profile_tab",
  "elementType": "Tab",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "tab[name='Profile']",
  "elementActionMethods": "click,isSelected",
  "locatorChain": "first"
}
```

### Dynamic Tab
```json
{
  "elementName": "tab_dynamic",
  "elementType": "Tab",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "tab[name='${tab_name}']",
  "elementActionMethods": "click",
  "isDynamic": true,
  "dynamicParameter": "tab_name"
}
```

## Dialog & Modal Patterns

### Modal Dialog
```json
{
  "elementName": "confirm_dialog",
  "elementType": "Dialog",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "dialog",
  "elementActionMethods": "getText,isOpen",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

### Alert Dialog
```json
{
  "elementName": "alert_message",
  "elementType": "Alert",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "alertdialog",
  "elementActionMethods": "getText,accept,dismiss",
  "locatorChain": "first"
}
```

## Grid & Table Patterns

### Data Grid
```json
{
  "elementName": "data_grid",
  "elementType": "Grid",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "grid",
  "elementActionMethods": "getRowCount,getCellValue",
  "locatorChain": "first"
}
```

### Grid Row
```json
{
  "elementName": "grid_row",
  "elementType": "Div",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "row",
  "elementActionMethods": "click",
  "locatorChain": "first"
}
```

### Table Cell
```json
{
  "elementName": "table_cell",
  "elementType": "GridCell",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "table tr:nth-child(${row}) td:nth-child(${col})",
  "elementActionMethods": "click,getText",
  "isDynamic": true,
  "dynamicParameter": "row,col"
}
```

## Tree Patterns

### Tree Navigation
```json
{
  "elementName": "file_tree",
  "elementType": "Tree",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "tree",
  "elementActionMethods": "click",
  "locatorChain": "first"
}
```

### Tree Item
```json
{
  "elementName": "tree_item",
  "elementType": "TreeItem",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "treeitem[name='${item_name}']",
  "elementActionMethods": "click,expand,collapse",
  "isDynamic": true,
  "dynamicParameter": "item_name"
}
```

## PageJsonManager
```python
from collab.ui.utils.pom_generator.page_json_manager import PageJsonManager, create_element

manager = PageJsonManager('projects/my_project')
# Check existing
existing = manager.get_existing_element_names('page.json')
# Add new elements
result = manager.add_elements('page.json', new_elements)
```

## Validation
```bash
python collab/ui/utils/pom_generator/page_json_manager.py <project> validate <file.json>
```
