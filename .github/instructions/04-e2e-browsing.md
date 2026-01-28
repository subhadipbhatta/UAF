# E2E Browsing Instructions

## CRITICAL: E2E Browsing is Mandatory

**All Page JSON files MUST be generated from actual E2E browsing using the Playwright MCP Server.** There are NO shortcuts or assumptions. Every page visited, every element captured, and every JSON file created must be based on real browser interaction and DOM scanning.

## Step 1: Start Browser Session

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
   - Use `mcp_playwright_browser_wait_for()` if needed for page loads
   - Wait for `networkidle` after each navigation

2. **On each page visited**:
   - Take a snapshot: `mcp_playwright_browser_snapshot()` to see the full page structure
   - This shows ALL interactive elements currently visible

3. **Record all pages visited** - you will create a Page JSON for EACH unique page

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

1. **Add a 20-second wait** after clicking the login button to allow manual OTP entry during test execution:
   ```python
   @when('the user clicks the login button')
   def click_login_button(page, login_page, logger):
       """Click the login button."""
       logger.info("Clicking login button")
       login_page.click_btn_login_button()
       
       # Wait 20 seconds for manual OTP entry if required
       logger.info("Waiting 20 seconds for manual OTP/verification entry (if required)...")
       page.wait_for_timeout(20000)
       
       page.wait_for_load_state('networkidle', timeout=60000)
       logger.info("Waited for page to load after login")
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

**After navigating to each page**, immediately capture the element details:

```
mcp_playwright_browser_snapshot()
```

The snapshot output provides:
- Element types (button, textbox, link, etc.)
- Element references (ref IDs) for clicking/interacting
- Element text and attributes
- Complete DOM structure

**These details are the source of truth for your Page JSON files.**
