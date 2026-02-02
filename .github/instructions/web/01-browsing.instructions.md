---
applyTo: src/projects/**/pagejsons_playwright/**/*.json, src/projects/**/tests/**
exclude: src/projects/salesforce*/**
---

# Web E2E Browsing

## ⚠️ MANDATORY: Browse Before Creating Artifacts

**NEVER copy Page JSONs or locators from other projects.**

Every Page JSON MUST be created from:
1. **Live browsing** of the target application
2. **DOM snapshot** of the actual page
3. **Element inspection** of real UI components

```
❌ FORBIDDEN: Copy login_page.json from project_A to project_B
✅ REQUIRED:  Browse project_B's login → Snapshot → Create fresh JSON
```

---

## Start Browser
```
mcp_playwright_browser_navigate(url="<target_url>")
```

## For Each Page
1. Navigate: `browser_navigate(url)`
2. Snapshot: `browser_snapshot()` - REQUIRED before JSON creation
3. Interact: `browser_click(ref)`, `browser_fill_form(ref, value)`

## Snapshot Analysis
From snapshot output, extract:
- Element roles (button, link, textbox)
- Element names/text
- Data attributes (data-test, data-testid)

## MCP to Page JSON Conversion

### Role-Based (Preferred)
**MCP:** `page.get_by_role("button", name="Save")`
**JSON:** `{"locatorIdentifierType": "role", "locatorIdentifierValue": "button[name='Save']"}`

### CSS Selector
**MCP:** `page.locator("[data-test='login-btn']")`
**JSON:** `{"locatorIdentifierType": "css_selector", "locatorIdentifierValue": "[data-test='login-btn']"}`

### Text
**MCP:** `page.get_by_text("Submit")`
**JSON:** `{"locatorIdentifierType": "text", "locatorIdentifierValue": "Submit"}`

## Locator Priority
1. `data-testid` / `data-test` - Most stable
2. `id` - Unique identifier
3. `role` - Semantic (button, link)
4. `css_selector` - Flexible
5. `text` - Last resort

## OTP Handling
When OTP required:
1. Pause and ask user for code
2. Enter code using `browser_fill_form`
3. Continue browsing

## Wait Strategy
Use `waitAction` in JSON, not in step definitions:
```json
{"waitAction": {"type": "wait_for_visible", "timeout": 30000, "state": "visible"}}
```
