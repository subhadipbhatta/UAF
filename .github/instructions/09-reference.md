# Reference Guide

## Key Framework Rules

1. **Selector Preference Order**: `id` > `css_selector` > `xpath`
2. **IMPORTANT - data-test vs data-testid**: 
   - Many sites use `data-test` attribute (e.g., SauceDemo)
   - The framework's `data-testid` locator type maps to `[data-testid='...']`
   - For `data-test` attributes, use `css_selector` with value `[data-test='value']`
   - Always verify the actual attribute name in the page source
3. **Page JSON Location**: `pagejsons_playwright/` directory with `_page.json` suffix
4. **POM Output Structure**: `pageobjects/pw_pages/<PageName>.py` (combined actions/verifications)
5. **Feature Files**: `features/` directory with `.feature` extension
6. **Step Definitions**: `tests/step_defs/test_*_steps.py` naming convention
7. **Feature File Path in Steps**: Use `../../features/<feature_name>.feature` (relative from step_defs)
8. **Import Pattern for Custom Projects**:
   ```python
   from projects.<project_name>.pageobjects.pw_pages.<PageName> import <PageName>
   ```
9. **Base Class**: All Page Objects inherit from `BasePagePlaywright`
10. **Element Naming**: Use `snake_case` for element names in JSON
11. **Locator Format in Generated POM**: `"type|value"` (e.g., `"id|username"`, `"css_selector|[data-test='login']"`)

---

## Locator Type Reference

| Locator Type | Format in JSON | Resulting Selector |
|--------------|----------------|-------------------|
| `id` | `"id"` + `"username"` | `#username` |
| `css_selector` | `"css_selector"` + `"[data-test='login']"` | `[data-test='login']` |
| `xpath` | `"xpath"` + `"//button[@type='submit']"` | `xpath=//button[@type='submit']` |
| `data-testid` | `"data-testid"` + `"submit-btn"` | `[data-testid='submit-btn']` |
| `name` | `"name"` + `"email"` | `[name='email']` |
| `text` | `"text"` + `"Submit"` | `text=Submit` |
| `role` | `"role"` + `"button"` | `role=button` |

**Note**: For sites using `data-test` attribute (like SauceDemo), always use:
```json
{
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "[data-test='element-name']"
}
```

---

## Wait Actions and Locator Chaining Reference

### Wait Action Types

| Wait Type | Use Case | Example |
|-----------|----------|---------|
| `wait_for_visible` | Element must be visible before interaction | Buttons, links, form fields |
| `wait_for_hidden` | Element must disappear before proceeding | Loading spinners, modals |
| `wait_for_attached` | Element exists in DOM (may not be visible) | Elements in collapsed sections |
| `wait_for_detached` | Element must be removed from DOM | Temporary notifications |

### Locator Chain Types

| Chain Type | Use Case | Example |
|------------|----------|---------|
| `first` | Multiple elements match, select first | Multiple "Save" buttons |
| `last` | Select last matching element | Last item in a list |
| `nth` | Select specific index (0-based) | Third item in a table |

### Common Patterns

**Pattern 1: Dynamic Search with Wait and Chaining**
```json
{
  "elementName": "search_result",
  "locatorIdentifierValue": "link[name='${search_term}']",
  "locatorChain": "first",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  },
  "isDynamic": true,
  "dynamicParameter": "search_term"
}
```

**Pattern 2: Loading Indicator**
```json
{
  "elementName": "loading_spinner",
  "waitAction": {
    "type": "wait_for_hidden",
    "timeout": 20000,
    "state": "hidden"
  }
}
```

**Pattern 3: Strict Mode Violation Fix**
```json
{
  "elementName": "action_button",
  "locatorChain": "first",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 10000,
    "state": "visible"
  }
}
```

---

## Playwright MCP Server Tools Quick Reference

**⚠️ CRITICAL: These tools are REQUIRED for all E2E browsing. See [00-mcp-server-setup.md](00-mcp-server-setup.md) for installation.**

| Purpose | Tool Name | Description |
|---------|-----------|-------------|
| Navigate to URL | `mcp_playwright_browser_navigate(url)` | Navigate browser to a URL (starts browser if not running) |
| Take Page Snapshot | `mcp_playwright_browser_snapshot()` | Capture accessibility tree and all page elements (REQUIRED for JSON creation) |
| Click Element | `mcp_playwright_browser_click(ref)` | Click element by reference ID from snapshot |
| Fill Form Field | `mcp_playwright_browser_fill_form(ref, value)` | Fill form field by reference ID |
| Type Text | `mcp_playwright_browser_type(text)` | Type text at current focus |
| Wait for Condition | `mcp_playwright_browser_wait(...)` | Wait for specific conditions |
| Get Current URL | `mcp_playwright_browser_get_url()` | Get current page URL |
| Go Back | `mcp_playwright_browser_go_back()` | Navigate back in browser history |
| Go Forward | `mcp_playwright_browser_go_forward()` | Navigate forward in browser history |
| Reload Page | `mcp_playwright_browser_reload()` | Reload current page |

**Key Notes:**
- **Browser starts automatically** on first `mcp_playwright_browser_navigate()` call
- **Snapshots are REQUIRED** - Always use `mcp_playwright_browser_snapshot()` before creating Page JSON files
- **Reference IDs** from snapshots are used for clicking/filling elements
- **No manual browser management** - MCP server handles browser lifecycle

---

## Updating Existing Page JSONs

### ⚠️ CRITICAL: Always Preserve Existing Elements

**When a page JSON already exists, you MUST compare it with newly scanned elements and NEVER delete existing element definitions.** Old elements must be preserved exactly as-is. Only add new elements that were not present in the original file.

### Step-by-Step Update Process

1. **Read the existing JSON file completely**
   - Load the entire JSON from the file into memory
   - Keep all existing elements intact in a separate variable

2. **Navigate and scan the current page state**
   - Use Playwright MCP server tools to navigate to the page: `mcp_playwright_browser_navigate(url)`
   - Take a fresh snapshot: `mcp_playwright_browser_snapshot()` (REQUIRED)
   - Extract all currently visible elements from the snapshot output

3. **Compare existing elements with scanned elements by `elementName`**
   - Create a set of existing element names: `{loc["elementName"] for loc in existing_json[0]["locators"]}`
   - For EACH freshly scanned element:
     - If `elementName` exists in the existing set → **SKIP IT** (preserve as-is, do NOT modify)
     - If `elementName` is NEW → **VALIDATE and ADD it**

4. **Identify ONLY NEW elements** not present in the existing file
   - Compare by `elementName` exclusively
   - Do NOT replace or modify any existing element definition
   - Do NOT update selectors, methods, or any other properties of existing elements

5. **Validate new element methods** against Element Type to Action/Verification Methods Mapping tables
   - `elementActionMethods` must contain ONLY supported methods for the `elementType`
   - `elementVerificationMethods` must contain ONLY supported methods for the `elementType`
   - Refer to **Page JSON Validation Rules** section for complete method mappings
   - Skip any new element with invalid methods (log warning)

6. **Append ONLY validated new locators** to the existing JSON array
   - Do NOT modify existing array elements
   - Add new elements to the END of the locators array
   - Preserve order: existing elements first, new elements last

7. **Write the updated JSON** back to the file
   - Ensure all existing elements are preserved verbatim
   - Confirm new elements are appended correctly

### Critical Rules for Update Operations

| Rule | Description | Consequence |
|------|-------------|-------------|
| **Preserve Existing** | Do NOT modify, delete, or replace any existing element | Breaking existing tests |
| **Compare by Name** | Use `elementName` as the unique identifier for comparison | Duplicate or missed elements |
| **Validate New Only** | Only validate methods for NEW elements being added | Invalid method errors |
| **Skip Unchanged** | If element name exists, skip it completely (don't touch it) | Accidental modifications |
| **Append Order** | Add new elements at the END, preserve existing order | Element reference confusion |

### Example Update Process with Safe Comparison

```python
import json

# STEP 1: Read EXISTING JSON file
with open(page_json_path, 'r') as f:
    existing_json = json.load(f)

# Keep a reference to existing elements - DO NOT MODIFY THESE
existing_locators = existing_json[0]["locators"]
existing_element_names = {loc["elementName"] for loc in existing_locators}

print(f"Existing elements in file: {existing_element_names}")

# STEP 2: Navigate and scan fresh elements (from E2E browsing)
# Use mcp_playwright_browser_snapshot() to capture current page state
freshly_scanned_locators = [...]  # from snapshot

# STEP 3: Compare and identify ONLY new elements
new_elements_to_add = []
for scanned_loc in freshly_scanned_locators:
    element_name = scanned_loc["elementName"]
    
    if element_name in existing_element_names:
        # PRESERVE: Element already exists - DO NOT MODIFY IT
        print(f"✓ Skipping existing element: {element_name}")
        continue
    else:
        # NEW: This element was not in the file before
        print(f"+ Found new element: {element_name}")
        new_elements_to_add.append(scanned_loc)

# STEP 4: Validate new elements
validated_new_elements = []
for new_loc in new_elements_to_add:
    # Validate methods before adding
    if validate_methods(
        new_loc["elementType"], 
        new_loc["elementActionMethods"], 
        new_loc["elementVerificationMethods"]
    ):
        validated_new_elements.append(new_loc)
        print(f"✓ Validated new element: {new_loc['elementName']}")
    else:
        print(f"✗ Warning: Invalid methods for {new_loc['elementName']}, SKIPPING")

# STEP 5: Append ONLY new validated elements (preserve existing)
existing_json[0]["locators"].extend(validated_new_elements)

# STEP 6: Write back to file
with open(page_json_path, 'w') as f:
    json.dump(existing_json, f, indent=2)

print(f"\n✓ Update complete:")
print(f"  - Existing elements preserved: {len(existing_locators)}")
print(f"  - New elements added: {len(validated_new_elements)}")
print(f"  - Total elements now: {len(existing_json[0]['locators'])}")
```

### Validation Before Adding New Locators

Before adding any new locator, ensure:
- `elementActionMethods` contains ONLY methods supported for the `elementType`
- `elementVerificationMethods` contains ONLY methods supported for the `elementType`
- Refer to the **Page JSON Validation Rules** section for the complete method mappings
- **Skip the element with a warning if validation fails** - do NOT add invalid elements

### What NOT to Do

❌ **DO NOT:** Modify existing element definitions  
❌ **DO NOT:** Delete existing elements  
❌ **DO NOT:** Update element selectors in existing elements  
❌ **DO NOT:** Change element types for existing elements  
❌ **DO NOT:** Remove elements that are not visible in the current page state  
❌ **DO NOT:** Replace the entire locators array - always preserve the existing elements

### What TO Do

✅ **DO:** Use the **PageJsonManager** utility for safe updates  
✅ **DO:** Compare by elementName first  
✅ **DO:** Skip existing elements completely  
✅ **DO:** Add ONLY new elements at the end  
✅ **DO:** Validate new element methods before adding  
✅ **DO:** Log which elements are being preserved vs. added  
✅ **DO:** Write back the complete merged JSON with all existing elements intact

### Quick Validation Command

Before running the POM generator, validate your page JSON files:

```bash
# Validate a specific file
python collab/ui/utils/pom_generator/page_json_manager.py projects/my_project validate cart_page.json

# Get summary of all page JSONs in project
python collab/ui/utils/pom_generator/page_json_manager.py projects/my_project summary
```
