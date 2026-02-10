---
applyTo: src/projects/salesforce*/**/pagejsons_playwright/**/*.json
---

# Salesforce Page JSON Patterns

## ⚠️ NO COPYING FROM OTHER PROJECTS

**NEVER copy Salesforce Page JSONs from other projects.**

Even between Salesforce orgs, DOM structures differ due to:
- Custom Lightning components
- Different page layouts
- Custom fields and objects
- Org-specific configurations

**Every Page JSON MUST be created from live DOM inspection of YOUR Salesforce org.**

```
❌ FORBIDDEN: Copy salesforce_health_crm/login_page.json to new project
✅ REQUIRED:  Browse YOUR org → Snapshot → Create fresh JSON
```

---

## Complete Page JSON Example
```json
[{
  "pageName": "AccountsListPage",
  "operation": "create",
  "parentClassName": "NA",
  "childClassNames": "NA",
  "locators": [
    {
      "elementName": "new_button",
      "elementType": "Button",
      "locatorIdentifierType": "css_selector",
      "locatorIdentifierValue": "article:has-text('Accounts') button:has-text('New')",
      "elementActionMethods": "click",
      "elementVerificationMethods": "verifyIsElementPresent",
      "locatorChain": "first",
      "waitAction": {"type": "wait_for_visible", "timeout": 10000, "state": "visible"}
    },
    {
      "elementName": "search_field",
      "elementType": "TextBox",
      "locatorIdentifierType": "role",
      "locatorIdentifierValue": "searchbox[name='Search this list...']",
      "elementActionMethods": "setText,getValue,clearText",
      "elementVerificationMethods": "verifyIsElementPresent",
      "waitAction": {"type": "wait_for_visible", "timeout": 10000, "state": "visible"}
    },
    {
      "elementName": "accounts_heading",
      "elementType": "Label",
      "locatorIdentifierType": "css_selector",
      "locatorIdentifierValue": "span:has-text('Accounts')",
      "elementActionMethods": "getText",
      "elementVerificationMethods": "verifyIsElementPresent",
      "waitAction": {"type": "wait_for_visible", "timeout": 30000, "state": "visible"}
    },
    {
      "elementName": "patient_link",
      "elementType": "Link",
      "locatorIdentifierType": "css_selector",
      "locatorIdentifierValue": "table a:has-text('${patient_name}')",
      "elementActionMethods": "click,getText",
      "elementVerificationMethods": "verifyIsElementPresent",
      "locatorChain": "first",
      "waitAction": {"type": "wait_for_visible", "timeout": 30000, "state": "visible"},
      "isDynamic": true,
      "dynamicParameter": "patient_name"
    }
  ]
}]
```

## Common Salesforce Elements

### App Launcher
```json
{
  "elementName": "app_launcher",
  "elementType": "Button",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "button[name='App Launcher']",
  "elementActionMethods": "click",
  "waitAction": {"type": "wait_for_visible", "timeout": 30000}
}
```

### Global Search
```json
{
  "elementName": "global_search",
  "elementType": "TextBox",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "combobox[name='Search...']",
  "elementActionMethods": "setText,clearText",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

### Record Type Selector
```json
{
  "elementName": "record_type_dropdown",
  "elementType": "ComboBox",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "label:has-text('Record Type') ~ div input",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

### More Tabs Menu
```json
{
  "elementName": "more_tabs_button",
  "elementType": "Button",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "button[name='More Tabs']",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
},
{
  "elementName": "care_plan_menu_item",
  "elementType": "Button",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "menuitem[name='Care Plan']",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 20000}
}
```

### Related List Actions
```json
{
  "elementName": "related_list_new",
  "elementType": "Button",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "article:has-text('${list_name}') button:has-text('New')",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "list_name"
}
```

### Modal Dialog
```json
{
  "elementName": "modal_save_button",
  "elementType": "Button",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "div.slds-modal.slds-fade-in-open button:has-text('Save')",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
},
{
  "elementName": "modal_cancel_button",
  "elementType": "Button",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "div.slds-modal.slds-fade-in-open button:has-text('Cancel')",
  "locatorChain": "first"
}
```

### Detail Page Fields
```json
{
  "elementName": "status_field_value",
  "elementType": "Label",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "records-record-layout-item:has-text('Status') lightning-formatted-text",
  "locatorChain": "first"
},
{
  "elementName": "edit_button",
  "elementType": "Button",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "records-record-layout-item:has-text('${field_name}') button[name='Edit']",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "field_name"
}
```

## ComboBox & Dropdown Patterns

### Lightning ComboBox (Picklist)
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
  "elementName": "priority_combobox",
  "elementType": "ComboBox",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "label:has-text('Priority') ~ div button[role='combobox']",
  "elementActionMethods": "click,selectOption",
  "locatorChain": "first"
}
```

### Dropdown Options Container (ListBox)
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

### Dynamic Option Selection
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

### Option with CSS (Lightning specific)
```json
{
  "elementName": "lightning_option",
  "elementType": "Option",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "lightning-base-combobox-item[data-value='${option_value}']",
  "elementActionMethods": "click",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "option_value"
}
```

### Multi-Select ListBox
```json
{
  "elementName": "multi_select_listbox",
  "elementType": "ListBox",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "div.slds-dueling-list__column lightning-base-combobox-item",
  "elementActionMethods": "click,getSelectedOptions",
  "locatorChain": "first"
}
```

## Menu Patterns

### Row Action Menu Trigger
```json
{
  "elementName": "row_action_button",
  "elementType": "Button",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "table tr:has-text('${row_name}') lightning-button-menu button",
  "elementActionMethods": "click",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "row_name"
}
```

### Action Menu Container
```json
{
  "elementName": "action_menu",
  "elementType": "Menu",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "menu",
  "elementActionMethods": "getText",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

### Menu Item Actions
```json
{
  "elementName": "edit_action",
  "elementType": "MenuItem",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "menuitem[name='Edit']",
  "elementActionMethods": "click",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
},
{
  "elementName": "delete_action",
  "elementType": "MenuItem",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "menuitem[name='Delete']",
  "elementActionMethods": "click",
  "locatorChain": "first"
},
{
  "elementName": "dynamic_menu_action",
  "elementType": "MenuItem",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "menuitem[name='${action_name}']",
  "elementActionMethods": "click",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "action_name"
}
```

## Tab Patterns

### Lightning Tab
```json
{
  "elementName": "details_tab",
  "elementType": "Tab",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "tab[name='Details']",
  "elementActionMethods": "click,isSelected",
  "locatorChain": "first"
},
{
  "elementName": "related_tab",
  "elementType": "Tab",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "tab[name='Related']",
  "elementActionMethods": "click",
  "locatorChain": "first"
}
```

### Dynamic Tab Selection
```json
{
  "elementName": "tab_dynamic",
  "elementType": "Tab",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "tab[name='${tab_name}']",
  "elementActionMethods": "click",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "tab_name",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

## Dialog Patterns

### Lightning Modal
```json
{
  "elementName": "edit_modal",
  "elementType": "Dialog",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "dialog",
  "elementActionMethods": "getText,isOpen",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 10000}
}
```

### Modal with Title
```json
{
  "elementName": "modal_by_title",
  "elementType": "Dialog",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "section.slds-modal:has-text('${modal_title}')",
  "elementActionMethods": "getText",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "modal_title"
}
```

### Modal Form Fields
```json
{
  "elementName": "modal_input_field",
  "elementType": "TextBox",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "div.slds-modal label:has-text('${field_label}') ~ input",
  "elementActionMethods": "setText,getValue,clearText",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "field_label"
}
```

## Grid & Table Patterns

### Lightning Data Grid
```json
{
  "elementName": "records_grid",
  "elementType": "Grid",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "grid",
  "elementActionMethods": "getRowCount",
  "locatorChain": "first"
}
```

### Grid Row by Content
```json
{
  "elementName": "grid_row_by_name",
  "elementType": "Div",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "table tbody tr:has-text('${row_text}')",
  "elementActionMethods": "click",
  "locatorChain": "first",
  "isDynamic": true,
  "dynamicParameter": "row_text"
}
```

### Grid Cell Value
```json
{
  "elementName": "cell_value",
  "elementType": "GridCell",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "table tr:has-text('${row_name}') td:nth-child(${col_num})",
  "elementActionMethods": "getText",
  "isDynamic": true,
  "dynamicParameter": "row_name,col_num"
}
```

## MCP to Salesforce JSON Conversion

### From MCP Snapshot
```
Button: "New" (in Cases related list)
→ Use sibling approach
```

### To Page JSON
```json
{
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "article:has-text('Cases') button:has-text('New')",
  "locatorChain": "first"
}
```
