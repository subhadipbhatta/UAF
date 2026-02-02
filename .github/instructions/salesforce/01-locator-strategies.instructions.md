---
applyTo: src/projects/salesforce*/**/*.json, src/projects/salesforce*/**/tests/**
---

# Salesforce Locator Strategies

## ⚠️ CRITICAL: Sibling and Child First Approach

### Locator Priority Order (Salesforce)
1. **Sibling-based locators** - Find element relative to stable sibling
2. **Child-first locators** - Find parent, then target child
3. **Role-based** - `role|button[name='New']`
4. **CSS with has-text** - `css_selector|span:has-text('Accounts')`
5. **Text locators** - `text|Patient Card`

### Why Sibling/Child First?
Salesforce Lightning DOM is deeply nested with dynamic IDs. Sibling/child approach:
- More stable than absolute paths
- Resistant to DOM restructuring
- Works across different Lightning themes

## Sibling-Based Locators

### Pattern: Label + Adjacent Input
```json
{
  "elementName": "status_field",
  "elementType": "ComboBox",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "label:has-text('Status') ~ input",
  "elementActionMethods": "selectByText",
  "waitAction": {"type": "wait_for_visible", "timeout": 30000}
}
```

### Pattern: Heading + Following Button
```json
{
  "elementName": "new_case_button",
  "elementType": "Button",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "article:has-text('Cases') button:has-text('New')",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

### Pattern: Row Label + Sibling Value
```json
{
  "elementName": "priority_value",
  "elementType": "Label",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "p:has-text('Priority') + p",
  "elementActionMethods": "getText"
}
```

## Child-First Locators

### Pattern: Parent Container → Child Element
```json
{
  "elementName": "modal_save_button",
  "elementType": "Button",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "div.slds-modal button:has-text('Save')",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

### Pattern: Card → Specific Action
```json
{
  "elementName": "patient_card_edit",
  "elementType": "Button",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "article:has-text('Patient Card') button[name='Edit']",
  "locatorChain": "first"
}
```

### Pattern: List → Item by Text
```json
{
  "elementName": "account_in_list",
  "elementType": "Link",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "table.slds-table a:has-text('${account_name}')",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "account_name",
  "waitAction": {"type": "wait_for_visible", "timeout": 30000}
}
```

## Role-Based Locators (Fallback)

### Buttons
```json
{"locatorIdentifierType": "role", "locatorIdentifierValue": "button[name='Save']"}
{"locatorIdentifierType": "role", "locatorIdentifierValue": "button[name='New']"}
{"locatorIdentifierType": "role", "locatorIdentifierValue": "button[name='More Tabs']"}
```

### Form Fields
```json
{"locatorIdentifierType": "role", "locatorIdentifierValue": "searchbox[name='Search this list...']"}
{"locatorIdentifierType": "role", "locatorIdentifierValue": "textbox[name='Care Plan Name']"}
{"locatorIdentifierType": "role", "locatorIdentifierValue": "combobox[name='Status']"}
```

### Navigation
```json
{"locatorIdentifierType": "role", "locatorIdentifierValue": "tab[name='Details']"}
{"locatorIdentifierType": "role", "locatorIdentifierValue": "menuitem[name='Care Plan']"}
{"locatorIdentifierType": "role", "locatorIdentifierValue": "link[name='${patient_name}']"}
```

## ComboBox, ListBox & Option Locators

### ComboBox (Lightning Dropdown)
```json
{
  "elementName": "status_combobox",
  "elementType": "ComboBox",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "combobox[name='Status']",
  "elementActionMethods": "click,selectOption,getSelectedOption",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

### ComboBox with Sibling Label
```json
{
  "elementName": "record_type_combobox",
  "elementType": "ComboBox",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "label:has-text('Record Type') ~ div lightning-base-combobox",
  "elementActionMethods": "click,selectOption",
  "locatorChain": "first"
}
```

### ListBox (Options Container)
```json
{
  "elementName": "status_listbox",
  "elementType": "ListBox",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "listbox",
  "elementActionMethods": "click,getSelectedOptions",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

### Option (Dropdown Item)
```json
{
  "elementName": "status_option",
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

### Option with Text Match
```json
{
  "elementName": "dropdown_option",
  "elementType": "Option",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "lightning-base-combobox-item span:has-text('${option_text}')",
  "elementActionMethods": "click",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "option_text"
}
```

## Menu & MenuItem Locators

### Menu
```json
{
  "elementName": "action_menu",
  "elementType": "Menu",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "menu",
  "elementActionMethods": "click",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

### MenuItem
```json
{
  "elementName": "edit_menu_item",
  "elementType": "MenuItem",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "menuitem[name='Edit']",
  "elementActionMethods": "click",
  "locatorChain": "first"
}
```

### MenuItem with Dynamic Name
```json
{
  "elementName": "action_menu_item",
  "elementType": "MenuItem",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "menuitem[name='${action_name}']",
  "elementActionMethods": "click",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "action_name",
  "waitAction": {"type": "wait_for_visible", "timeout": 15000}
}
```

## Tab & Dialog Locators

### Tab
```json
{
  "elementName": "details_tab",
  "elementType": "Tab",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "tab[name='Details']",
  "elementActionMethods": "click,isSelected",
  "locatorChain": "first"
}
```

### Dialog (Modal)
```json
{
  "elementName": "edit_dialog",
  "elementType": "Dialog",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "dialog",
  "elementActionMethods": "getText,isOpen",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

### Dialog with Title
```json
{
  "elementName": "create_record_dialog",
  "elementType": "Dialog",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "div.slds-modal:has-text('${dialog_title}')",
  "elementActionMethods": "getText",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "dialog_title"
}
```

## Grid & Table Locators

### Grid
```json
{
  "elementName": "records_grid",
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
  "elementActionMethods": "click,getText",
  "locatorChain": "first"
}
```

### Grid Cell by Column
```json
{
  "elementName": "status_cell",
  "elementType": "GridCell",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "table tr:has-text('${row_name}') td:nth-child(${column_index})",
  "elementActionMethods": "click,getText",
  "isDynamic": true,
  "dynamicParameter": "row_name,column_index"
}
```

## Tree & TreeItem Locators

### Tree
```json
{
  "elementName": "navigation_tree",
  "elementType": "Tree",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "tree",
  "elementActionMethods": "click",
  "locatorChain": "first"
}
```

### TreeItem
```json
{
  "elementName": "tree_node",
  "elementType": "TreeItem",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "treeitem[name='${node_name}']",
  "elementActionMethods": "click,expand,collapse",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "node_name"
}
```

## Avoid These Patterns

### ❌ CSS Classes (Change frequently)
```json
// WRONG
{"locatorIdentifierValue": ".slds-button"}
```

### ❌ XPath with Position (Fragile)
```json
// WRONG
{"locatorIdentifierValue": "//button[1]"}
```

### ❌ Dynamic IDs
```json
// WRONG
{"locatorIdentifierValue": "#j_id0:j_id1:button"}
```

## Multiple Elements - Always Use locatorChain
```json
{
  "elementName": "more_tabs_button",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "button[name='More Tabs']",
  "locatorChain": "first"
}
```

## Dynamic Element Naming (CRITICAL)

### ⚠️ Avoid Double `_dynamic` Suffix
When `isDynamic: true`, POM generator adds `_dynamic` automatically.

**DO NOT include `_dynamic` in elementName:**
```json
// ✅ CORRECT
{
  "elementName": "account_link",  // No _dynamic in name
  "isDynamic": true,
  "dynamicParameter": "account_name"
}
// Generated method: click_link_account_link_dynamic(account_name)

// ⚠️ WRONG - causes double suffix
{
  "elementName": "account_link_dynamic",  // _dynamic in name
  "isDynamic": true,
  "dynamicParameter": "account_name"
}
// Generated method: click_link_account_link_dynamic_dynamic(account_name)
```

### Step Definition Usage
Always verify method names in generated Page Object:
```python
# For elementName: "patient_record" with isDynamic: true
patient_page.click_link_patient_record_dynamic("John Doe")

# For elementName: "patient_record_dynamic" with isDynamic: true
patient_page.click_link_patient_record_dynamic_dynamic("John Doe")
```
