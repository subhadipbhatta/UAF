# DOM Element Verification Instructions

## CRITICAL: Verify Element Type from DOM — Never Trust Test Prompts or Visual Appearance

**ALWAYS** determine `elementType` by inspecting the actual HTML tag in the page snapshot or DOM. **NEVER** assume the element type based on:
- What the test scenario calls it ("button", "dropdown", "link")
- What user prompt implies ("Click Delete button")
- Visual appearance (something that looks like a button might be a `<div>` or `<a>`)
- Element position or styling

### Why This Matters

Test prompts use casual language ("click the Delete button") but the real DOM element may be a completely different tag. Using the wrong `elementType` causes:
- Wrong prefix in `elementName` (e.g. `btn_` instead of `mnu_`)
- Wrong `elementActionMethods` (validation failure)
- Wrong generated POM method signatures

### Element Type Resolution Rules

**Step 1:** Take a snapshot or inspect the DOM for the target element.

**Step 2:** Map the actual HTML tag/role to the correct `elementType` using this table:

| Actual HTML Tag / Attribute | Correct `elementType` | Prefix | Example XPath |
|---|---|---|---|
| `<button>` | Button | `btn_` | `//button[@name='Save']` |
| `<div title="X">` (acting as button) | Div | `div_` | `//div[@title='New']` |
| `<div role="button">` | Button | `btn_` | `//div[@role='button' and @title='New']` |
| `<input type="text">`, `<input type="password">`, `<input>` (no type) | TextBox | `tb_` | `//input[@name='Name']` |
| `<a>` (anchor tag) | Link | `link_` | `//a[@title='Edge Communications']` |
| `<a role="menuitem">` | MenuItem | `mnu_` | `//a[@role='menuitem' and @title='Delete']` |
| `<div>` (generic container) | Div | `div_` | `//div[@data-aura-rendered-by]` |
| `<span>`, `<p>`, `<lightning-formatted-text>` (read-only text) | Label | `lb_` | `//span[text()='Stage']` |
| `<table>` | Grid | `grd_` | `//table[contains(@class,'slds-table')]` |
| `<select>` | DropDown | `dd_` | `//select[@name='Country']` |
| `<input type="checkbox">` | CheckBox | `chk_` | `//input[@type='checkbox']` |
| `<input type="radio">` | RadioButton | `rb_` | `//input[@type='radio']` |
| `<textarea>` | TextArea | `ta_` | `//textarea[@name='Description']` |
| `<button>` with combobox `aria-*` attributes | ComboBox | `cmb_` | `//button[@aria-label='Stage']` |
| `<lightning-base-combobox-item>`, `<li role="option">` | Option | `opt_` | `//lightning-base-combobox-item[@data-value='X']` |
| `<img>` | Image | `img_` | `//img[@alt='Profile']` |
| `<iframe>` | Iframe | `iframe_` | `//iframe[@title='Chat']` |

**Step 3:** If the tag is ambiguous (e.g. a `<div>` acting as a button), check for:
- `role="button"` → use **Button** (`btn_`)
- `role="menuitem"` → use **MenuItem** (`mnu_`)
- `role="link"` → use **Link** (`link_`)
- `role="tab"` → use **Tab** (`tab_`)
- `role="option"` → use **Option** (`opt_`)
- `role="checkbox"` → use **CheckBox** (`chk_`)
- `role="dialog"` → use **Dialog** (`dlg_`)

### Common Salesforce Mismatches

| Test Prompt Says | Actual DOM Element (from snapshot) | Correct Type | Correct Locator Example |
|---|---|---|---|
| "Click New button" | `<div title="New">New</div>` | **Div** (`div_`) | `//div[@title='New']` |
| "Click Delete button" | `<a role="menuitem">Delete</a>` | **MenuItem** (`mnu_`) | `//a[@role='menuitem' and @title='Delete']` |
| "Click Edit button" | `<a role="menuitem">Edit</a>` | **MenuItem** (`mnu_`) | `//a[@role='menuitem' and @title='Edit']` |
| "Click Save button" | `<button name="SaveEdit">` | **Button** (`btn_`) | `//button[@name='SaveEdit']` |
| "Click the opportunity link" | `<a data-refid="recordId">` | **Link** (`link_`) | `//a[@data-refid='recordId' and @title='${name}']` |
| "Enter value in dropdown" | `<button aria-label="Stage">` | **ComboBox** (`cmb_`) | `//button[@aria-label='Stage']` |
| "Select option" | `<lightning-base-combobox-item>` | **Option** (`opt_`) | `//lightning-base-combobox-item[@data-value='${value}']` |
| "Check the field label" | `<span>` or `<lightning-formatted-text>` | **Label** (`lb_`) | `//span[text()='Stage']` |
| "Click Show more actions button" | `<button title="Show more actions">` | **Button** (`btn_`) | `//button[@title='Show more actions']` |

### Enforcement Workflow

**MANDATORY STEPS before creating ANY locator:**

1. **SNAPSHOT** — Take a snapshot of the page showing the target element
   - Output: `mcp_playwright_browser_snapshot()` result with full DOM

2. **SEARCH** — Find the element in snapshot output
   - Search for element's visible text, title attribute, or label
   - Locate the exact HTML structure surrounding it
   - Output: `Found: <button name="SaveEdit">Save</button>`

3. **VERIFY TYPE** — Map HTML tag to elementType using table above
   - Check tag name first (`<button>`, `<a>`, `<div>`, `<input>`, etc.)
   - Check `role` attribute if tag is generic (`<div role="button">`)
   - Check `type` attribute for inputs (`<input type="text">`)
   - Output: `Tag: <button> → elementType: Button → prefix: btn_`

4. **TEST LOCATOR** — Verify XPath works before adding to JSON
   ```javascript
   mcp_playwright_browser_evaluate(`
     (page) => {
       const result = document.evaluate(
         "//button[@name='SaveEdit']",
         document,
         null,
         XPathResult.FIRST_ORDERED_NODE_TYPE,
         null
       ).singleNodeValue;
       return result !== null;
     }
   `)
   ```
   - Output: `✅ Locator verified: //button[@name='SaveEdit']`

5. **LOG MISMATCHES** — If actual type differs from prompt
   - Output: `⚠️ Mismatch: Prompt says "Delete button" but DOM shows <a role="menuitem">Delete</a> → using MenuItem (mnu_) not Button (btn_)`

6. **ADD TO JSON** — Create locator entry with correct elementType and prefix
   ```json
   {
     "elementName": "btn_save",
     "elementType": "Button",
     "locator": "//button[@name='SaveEdit']",
     "elementActionMethods": ["click"]
   }
   ```

### Error Prevention

**NEVER do these:**
- ❌ Assume element type from prompt ("click the button" → must be Button)
- ❌ Guess element type from visual appearance
- ❌ Skip snapshot verification step
- ❌ Add locator without testing it first
- ❌ Mix up prefixes (using `btn_` for a `<div>` or `<a>` element)

**ALWAYS do these:**
- ✅ Inspect actual HTML tag from snapshot
- ✅ Check for `role` attribute on generic tags
- ✅ Map tag to elementType using verification table
- ✅ Test locator with evaluate() before saving
- ✅ Log when actual type differs from prompt expectation

### Quick Reference: Tag → Type Mapping

```
<button>           → Button (btn_)
<input type="X">   → TextBox (tb_), CheckBox (chk_), RadioButton (rb_)
<textarea>         → TextArea (ta_)
<select>           → DropDown (dd_)
<a>                → Link (link_) OR MenuItem (mnu_) if role="menuitem"
<div>              → Div (div_) OR check role attribute
<span>, <p>        → Label (lb_)
<table>            → Grid (grd_)
<img>              → Image (img_)
<iframe>           → Iframe (iframe_)
```

### Summary

Before creating each locator, always follow this mantra:

> **"Snapshot → Search → Verify Type → Test Locator → Log Mismatches → Add to JSON"**

The test prompt is just a guide. The DOM snapshot is the source of truth.
