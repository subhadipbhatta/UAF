# E2E Browsing Instructions

## ⚠️ CRITICAL: MCP Server is MANDATORY

**Before starting E2E browsing, you MUST verify the Playwright MCP Server is installed and configured.** See **[00-mcp-server-setup.md](00-mcp-server-setup.md)** for installation and verification steps.

**All Page JSON files MUST be generated from actual E2E browsing using the Playwright MCP Server.** There are NO shortcuts or assumptions. Every page visited, every element captured, and every JSON file created must be based on real browser interaction and DOM scanning.

**❌ NEVER create Page JSON files without:**
- Actually navigating to the page using `mcp_playwright_browser_navigate()`
- Taking a snapshot using `mcp_playwright_browser_snapshot()`
- Interacting with elements using MCP tools (`mcp_playwright_browser_click()`, `mcp_playwright_browser_fill_form()`, etc.)

**✅ ALWAYS use Playwright MCP Server tools:**
- `mcp_playwright_browser_navigate()` - Navigate to pages
- `mcp_playwright_browser_click()` - Click elements
- `mcp_playwright_browser_fill_form()` - Fill form fields
- `mcp_playwright_browser_snapshot()` - Capture page structure (REQUIRED for JSON creation)
- `mcp_playwright_browser_wait()` - Wait for conditions
- Other MCP tools as needed

## Step 0: Verify MCP Server is Available

**Before starting E2E browsing, verify MCP server tools are available:**

1. Check that MCP tools like `mcp_playwright_browser_navigate` are accessible
2. If tools are not available, follow **[00-mcp-server-setup.md](00-mcp-server-setup.md)** to install and configure
3. Restart Cursor/VS Code if MCP server was just installed

**If MCP server is not available, STOP and install it before proceeding.**

## Step 1: Start Browser Session

Use the Playwright MCP tools to launch a browser:

Use the Playwright MCP tools to launch a browser:

```
mcp_playwright_browser_navigate(url="<user_provided_url>")
```

This initializes a real browser instance that will remain open for the entire E2E flow.

## Step 2: Navigate and Browse E2E - Follow User Steps Exactly

Navigate through the application step-by-step following EXACTLY what the user specified:

1. **For each user step**:
   - Use `mcp_playwright_browser_navigate()` to go to pages
   - Use `mcp_playwright_browser_fill_form()` to enter data
   - Use `mcp_playwright_browser_click()` to interact with buttons/links
   - **⚠️ NEVER use `networkidle` waits** - Salesforce Lightning has continuous background network activity
   - **✅ ALWAYS wait for specific elements** - Identify key elements that appear after navigation/actions
   - Use `mcp_playwright_browser_snapshot()` to identify stable locators for wait elements

2. **On each page visited**:
   - Take a snapshot: `mcp_playwright_browser_snapshot()` to see the full page structure
   - This shows ALL interactive elements currently visible
   - **Identify stable locators** - Look for `role` attributes with `name` values (most stable for Salesforce)
   - **Identify wait elements** - Note which elements appear after navigation/actions (use these for `waitAction` in JSON)

3. **Record all pages visited** - you will create a Page JSON for EACH unique page

### ⚠️ CRITICAL: Element-Based Waits for Salesforce

**Salesforce Lightning applications use continuous background network activity (long polling, real-time updates).**

**❌ NEVER use:**
```python
page.wait_for_load_state('networkidle', timeout=30000)  # Will timeout in Salesforce
```

**✅ ALWAYS use element-based waits in page JSON:**
```json
{
  "elementName": "page_heading",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  }
}
```

**Then in step definitions:**
```python
# Wait handled automatically by page object method
accounts_list_page.is_present_lb_accounts_heading()  # Includes waitAction from JSON
```

### Handling OTP (One-Time Password) Prompts

**When encountering OTP challenges during E2E browsing:**

1. **Pause the browser interaction** - Do NOT attempt to guess or automate OTP entry
2. **Stop and ask the user** in the chat with format:
   ```
   OTP Required: The application is requesting a one-time password.
   Please provide the OTP code received on your registered email/phone.
   
   Waiting for your response...
   ```
3. **Wait for user to provide the OTP code** in their chat response
4. **Enter the provided OTP** using `mcp_playwright_browser_fill_form()` or `mcp_playwright_browser_type()`
5. **Continue E2E browsing** after successful authentication

**Example Scenario:**
```
[Browser shows OTP input field]
Agent: "OTP code required. What is the 6-digit code you received?"
User: "466668"
Agent: [Enters code and continues browsing]
```

**IMPORTANT: OTP Handling in Generated Test Step Definitions**

When generating step definitions for login flows that may require OTP/email verification:

1. **Add a timeout wait** after clicking the login button to allow manual OTP entry during test execution:
   ```python
   @when('the user clicks the login button')
   def click_login_button(page, login_page, logger):
       """Click the login button."""
       logger.info("Clicking login button")
       login_page.click_btn_login_button()
       
       # Wait for manual OTP entry if required (Salesforce verification)
       logger.info("Waiting 50 seconds for manual OTP/verification entry (if required)...")
       page.wait_for_timeout(50000)
       
       # ⚠️ NEVER use networkidle - Use element-based wait from JSON
       # Wait for App Launcher or key element that appears after login
       # This should be configured in page JSON with waitAction
       page.get_by_role("button", name="App Launcher").wait_for(state="visible", timeout=60000)
       logger.info("Login completed - App Launcher visible")
   ```

2. **Better approach - Use page object method with waitAction:**
   ```python
   @when('the user clicks the login button')
   def click_login_button(page, login_page, home_dashboard_page, logger):
       """Click the login button."""
       logger.info("Clicking login button")
       login_page.click_btn_login_button()
       
       # Wait for manual OTP entry if required
       logger.info("Waiting 50 seconds for manual OTP/verification entry (if required)...")
       page.wait_for_timeout(50000)
       
       # Use page object method - waitAction handled in JSON
       home_dashboard_page.is_present_btn_app_launcher()  # Includes waitAction from JSON
       logger.info("Login completed")
   ```

2. **Document the manual OTP step** in the test README or comments:
   - Tests may pause for 20 seconds after login button click
   - User should manually enter OTP code during this wait period
   - This allows tests to handle email verification/OTP without automation

3. **Alternative approaches** (if OTP automation is required):
   - Use authenticated browser profiles/sessions to bypass OTP
   - Integrate with OTP service APIs for code retrieval
   - Use test accounts with OTP disabled (if available)

## Step 3: Scan DOM Elements on Each Page (Required for JSON Creation)

**After navigating to each page**, immediately capture the element details using MCP server:

```
mcp_playwright_browser_snapshot()
```

**⚠️ CRITICAL: You MUST use `mcp_playwright_browser_snapshot()` - DO NOT create JSON files without snapshots.**

The snapshot output provides:
- Element types (button, textbox, link, etc.)
- Element references (ref IDs) for clicking/interacting
- Element text and attributes
- Complete DOM structure
- Accessibility tree data (more reliable than screenshots)

**These details from the snapshot are the ONLY source of truth for your Page JSON files.**

**❌ NEVER:**
- Create JSON elements based on assumptions
- Copy locators from other projects without verifying via snapshot
- Use locators you haven't seen in a snapshot

**✅ ALWAYS:**
- Take a snapshot on every page before creating JSON
- Extract element details directly from snapshot output
- Verify element visibility and attributes in the snapshot before adding to JSON

### Identifying Elements That Need Wait Actions or Chaining

When creating Page JSON files from snapshots, pay attention to:

1. **Elements that appear after delays** - If you notice elements loading after page navigation, add `waitAction`:
   ```json
   {
     "waitAction": {
       "type": "wait_for_visible",
       "timeout": 30000,
       "state": "visible"
     }
   }
   ```

2. **Multiple matching elements** - If the snapshot shows multiple elements with the same text/selector, add `locatorChain`:
   ```json
   {
     "locatorChain": "first"
   }
   ```

3. **Dynamic content** - If element text/attributes vary (e.g., patient names, IDs), use dynamic locators:
   ```json
   {
     "locatorIdentifierValue": "link[name='${patient_name}']",
     "isDynamic": true,
     "dynamicParameter": "patient_name"
   }
   ```

4. **Loading indicators** - Elements that disappear after loading should use `wait_for_hidden`:
   ```json
   {
     "waitAction": {
       "type": "wait_for_hidden",
       "timeout": 15000,
       "state": "hidden"
     }
   }
   ```

### Common Patterns During E2E Browsing

**Pattern 1: Search and Select from Results**
- After searching, wait for results to appear
- Use `locatorChain: "first"` if multiple results match
- Use dynamic locator if searching by name/text

**Pattern 2: Form Submission**
- Wait for submit button to be visible
- After clicking, wait for loading spinner to disappear
- Wait for success message or next page to load

**Pattern 3: Navigation Menus**
- Use `locatorChain: "first"` for menu items that appear multiple times
- Wait for dropdown menus to be visible before interaction

**Pattern 4: Data Tables**
- Wait for table to be visible before accessing rows
- Use dynamic locators for row-specific actions
- Use `locatorChain: "first"` for column headers or action buttons
