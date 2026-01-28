# Playwright MCP Server Setup and Installation

## ⚠️ CRITICAL: MCP Server is MANDATORY

**The Playwright MCP Server MUST be installed and configured before generating any Page JSON files.** All E2E browsing MUST be performed using MCP server tools. There are NO exceptions or alternatives.

**Note:** Existing Page JSON files in the codebase may have been created before this requirement was enforced. Going forward, ALL new Page JSON files MUST be created using MCP server snapshots.

---

## Prerequisites

- **Node.js 18 or newer** - Required for running the MCP server
- **npm/npx** - Package manager (comes with Node.js)
- **Cursor IDE** or **VS Code** with MCP support

### Verify Node.js Installation

```bash
node --version  # Should show v18.x.x or higher
npm --version   # Should show version number
```

If Node.js is not installed, download from [nodejs.org](https://nodejs.org/).

---

## Installation Steps

### Step 1: Install Playwright MCP Server

The MCP server is configured to run via `npx` (no local installation needed), but you should verify it works:

```bash
# Test that the MCP server can be invoked
npx @playwright/mcp@latest --help
```

**Note**: The first run will download the package automatically. Ensure you have network access.

### Step 2: Configure MCP Server in Cursor/VS Code

The MCP server configuration is stored in `.vscode/mcp.json` (works for both VS Code and Cursor).

**Current Configuration** (already set up in this project):

```json
{
  "inputs": [],
  "servers": {
    "playwright": {
      "command": "npx",
      "args": [
        "@playwright/mcp@latest",
        "--browser",
        "chromium",
        "--caps",
        "tabs,pdf,history,wait,files,install"
      ],
      "env": {
        "PLAYWRIGHT_MCP_CAPS": "{\"browserAutomation\":true,\"launchOptions\":{\"headless\":false,\"args\":[\"--disable-save-password-bubble\",\"--disable-password-manager-reauthentication\",\"--disable-features=AutofillServerCommunication\"]}}"
      }
    }
  }
}
```

**Configuration Details:**
- **Browser**: Chromium (can be changed to `firefox` or `webkit`)
- **Headless**: `false` (browser window visible for debugging)
- **Caps**: Full capabilities including browser automation, tabs, PDF, history, wait, files, and install

### Step 3: Restart Cursor/VS Code

**After configuring MCP server, you MUST restart Cursor/VS Code** for the changes to take effect.

1. Close Cursor/VS Code completely
2. Reopen the workspace
3. Verify MCP server is available (see verification steps below)

**⚠️ IMPORTANT:** If MCP tools are not available after restart, check:
- MCP server logs in Cursor (Settings → MCP → View logs)
- Node.js is installed and in PATH
- Network access is available for `npx` to download packages

---

## Verification

### Verify MCP Server is Available

After restarting Cursor/VS Code, verify the MCP server is working:

1. **Check MCP Server Status**:
   - In Cursor: Settings → MCP → Check if "playwright" server is listed and active
   - Look for any error messages in the MCP server logs
   - Status should show "Connected" or "Running"

2. **Test MCP Tools Availability**:
   The following MCP tools should be available in the AI assistant:
   - `mcp_playwright_browser_navigate()` - Navigate to URLs
   - `mcp_playwright_browser_click()` - Click elements
   - `mcp_playwright_browser_fill_form()` - Fill form fields
   - `mcp_playwright_browser_snapshot()` - Capture page structure
   - `mcp_playwright_browser_wait()` - Wait for conditions
   - And other Playwright MCP tools

3. **Perform a Test Navigation**:
   Ask the AI assistant to:
   ```
   Use mcp_playwright_browser_navigate(url="https://example.com")
   ```
   If the browser opens and navigates successfully, the MCP server is working correctly.

### How to Know if MCP Server is Working

**✅ MCP Server is Working When:**
- You can ask the AI to navigate to a URL and it successfully opens a browser
- The AI can take snapshots and show you page elements
- MCP tools appear in the AI's available tools list

**❌ MCP Server is NOT Working When:**
- AI says "Tool not found: mcp_playwright_browser_navigate"
- AI cannot open a browser
- MCP server shows errors in Cursor settings
- Browser doesn't launch when requested

---

## Troubleshooting

### Issue: MCP Server Not Found

**Symptoms**: Tools like `mcp_playwright_browser_navigate` are not available.

**Solutions**:
1. **Restart Cursor/VS Code completely** - This is the most common fix
2. Verify `.vscode/mcp.json` exists and has correct syntax (no JSON errors)
3. Check Node.js version: `node --version` (must be 18+)
4. Verify network access for `npx` to download packages
5. Check Cursor Settings → MCP → View logs for error messages
6. Try manually running: `npx @playwright/mcp@latest --help` in terminal

### Issue: Browser Won't Launch

**Symptoms**: MCP tools return errors about browser launch.

**Solutions**:
1. Install Playwright browsers: `npx playwright install chromium`
2. Check if browser executable exists in system PATH
3. Verify `PLAYWRIGHT_MCP_CAPS` environment variable is correctly formatted (valid JSON)
4. Check MCP server logs for specific browser launch errors

### Issue: Permission Errors

**Symptoms**: Access denied or permission errors when launching browser.

**Solutions**:
1. On Windows: Run Cursor/VS Code as Administrator (if needed)
2. Check browser executable permissions
3. Verify user data directory is writable

### Issue: Network Access Blocked

**Symptoms**: `npx` cannot download `@playwright/mcp` package.

**Solutions**:
1. Ensure network access is available
2. Check firewall/proxy settings
3. Try manual installation: `npm install -g @playwright/mcp`

### Issue: MCP Server Shows as Disconnected

**Symptoms**: MCP server appears in settings but shows "Disconnected" status.

**Solutions**:
1. Restart Cursor/VS Code
2. Check MCP server logs for connection errors
3. Verify Node.js is accessible from Cursor's environment
4. Try removing and re-adding the MCP server configuration

---

## Configuration File Location

- **VS Code/Cursor**: `.vscode/mcp.json` (workspace-level)
- **Cursor Global**: `~/.cursor/mcp.json` (user-level, if exists)
- **VS Code Global**: User settings JSON (if configured globally)

**This project uses workspace-level configuration** (`.vscode/mcp.json`).

**Note:** If you have both `.cursor/mcp.json` and `.vscode/mcp.json`, ensure they match or remove the duplicate.

---

## MCP Server Capabilities

The configured MCP server provides:

| Capability | Description |
|------------|-------------|
| **browserAutomation** | Full browser control (navigate, click, fill, etc.) |
| **tabs** | Multiple tab management |
| **pdf** | PDF generation from pages |
| **history** | Browser history navigation |
| **wait** | Element waiting and conditions |
| **files** | File download/upload handling |
| **install** | Browser installation management |

---

## Important Notes

1. **Always Use MCP Server**: Never create Page JSON files without actual E2E browsing using MCP tools
2. **No Screenshots**: MCP server uses accessibility tree, not screenshots (more reliable)
3. **Real Browser**: Browser runs in non-headless mode for visibility and debugging
4. **Session Persistence**: Browser sessions persist across MCP tool calls within the same conversation
5. **Network Access Required**: First-time setup requires network to download Playwright MCP package
6. **Restart Required**: After configuring MCP server, Cursor/VS Code MUST be restarted

---

## Understanding Existing Page JSONs

**Question:** "How were existing Page JSON files created if MCP server wasn't available?"

**Answer:** 
- Existing Page JSON files (like `login_page.json`, `home_dashboard_page.json`) were likely created **before** the MCP server requirement was enforced
- These files may have been created manually or using other methods
- **Going forward**, ALL new Page JSON files MUST be created using MCP server snapshots
- If you need to update existing Page JSONs, you should:
  1. Navigate to the page using `mcp_playwright_browser_navigate()`
  2. Take a fresh snapshot using `mcp_playwright_browser_snapshot()`
  3. Update the JSON based on the snapshot output
  4. Preserve existing elements (only add new ones)

---

## Next Steps

After verifying MCP server installation:

1. Read **[01-overview.md](01-overview.md)** for role and requirements
2. Follow **[04-e2e-browsing.md](04-e2e-browsing.md)** for E2E browsing instructions
3. Use **[05-page-json.md](05-page-json.md)** to create Page JSON files from snapshots

---

## References

- [Playwright MCP Documentation](https://github.com/microsoft/playwright-mcp)
- [MCP Protocol Specification](https://modelcontextprotocol.io/)
- [Cursor MCP Setup Guide](https://docs.cursor.com/mcp)
