# MCP Server Setup

## Prerequisites
- Node.js 18+
- Cursor IDE or VS Code with MCP support

## Installation
```bash
npx @playwright/mcp@latest --help
```

## Configuration (.vscode/mcp.json)
```json
{
  "servers": {
    "playwright": {
      "command": "npx",
      "args": ["@playwright/mcp@latest", "--browser", "chromium", "--caps", "tabs,pdf,history,wait,files,install"],
      "env": {
        "PLAYWRIGHT_MCP_CAPS": "{\"browserAutomation\":true,\"launchOptions\":{\"headless\":false,\"args\":[\"--disable-save-password-bubble\"]}}"
      }
    }
  }
}
```

## Verification
After restart, verify MCP tools are available:
- `mcp_playwright_browser_navigate(url)`
- `mcp_playwright_browser_snapshot()`
- `mcp_playwright_browser_click(ref)`
- `mcp_playwright_browser_fill_form(ref, value)`

## MCP Tools Reference
| Tool | Purpose |
|------|---------|
| `browser_navigate` | Navigate to URL |
| `browser_snapshot` | Capture page structure (REQUIRED for JSON) |
| `browser_click` | Click element by ref |
| `browser_fill_form` | Fill form field |
| `browser_wait` | Wait for conditions |
