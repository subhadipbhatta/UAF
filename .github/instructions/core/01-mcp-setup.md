# MCP Server Setup

## Prerequisites
- Node.js 18+
- Cursor IDE or VS Code with MCP support

## MCP Server
The framework uses `@playwright/mcp` (Playwright MCP Server) for browser automation and DOM capture.

## Configuration (.vscode/mcp.json or .cursor/mcp.json)
```json
{
  "servers": {
    "playwright": {
      "command": "npx",
      "args": ["@playwright/mcp@latest", "--browser", "chromium", "--caps", "tabs,pdf,history,wait,files,install"]
    }
  }
}
```

## Verification
Verify MCP tools are available by checking the MCP panel in Cursor IDE.
The server should be listed as `playwright`.

## Available Playwright MCP Tools

### Core Automation (Always Available)
| Tool | Purpose | Parameters |
|------|---------|------------|
| `browser_navigate` | Navigate to URL | `url` |
| `browser_navigate_back` | Go back in history | - |
| `browser_snapshot` | Capture page structure (REQUIRED before interactions) | `filename?` |
| `browser_click` | Click element | `element?`, `ref`, `doubleClick?`, `button?`, `modifiers?` |
| `browser_type` | Type text into element | `element?`, `ref`, `text`, `submit?`, `slowly?` |
| `browser_fill_form` | Fill multiple form fields | `fields[]` |
| `browser_hover` | Hover over element | `element?`, `ref` |
| `browser_select_option` | Select dropdown option | `element?`, `ref`, `values[]` |
| `browser_drag` | Drag and drop | `startElement`, `startRef`, `endElement`, `endRef` |
| `browser_press_key` | Press keyboard key | `key` |
| `browser_file_upload` | Upload files | `paths[]?` |
| `browser_evaluate` | Execute JavaScript | `function`, `element?`, `ref?` |
| `browser_run_code` | Run Playwright code snippet | `code` |
| `browser_handle_dialog` | Handle alert/confirm/prompt | `accept`, `promptText?` |
| `browser_wait_for` | Wait for conditions | `time?`, `text?`, `textGone?` |
| `browser_close` | Close the page | - |

### Page Inspection
| Tool | Purpose | Parameters |
|------|---------|------------|
| `browser_snapshot` | Get accessibility tree with element refs | `filename?` |
| `browser_take_screenshot` | Capture screenshot | `type?`, `filename?`, `element?`, `ref?`, `fullPage?` |
| `browser_console_messages` | Get console output | `level?`, `filename?` |
| `browser_network_requests` | List network requests | `includeStatic?`, `filename?` |

### Tab Management
| Tool | Purpose | Parameters |
|------|---------|------------|
| `browser_tabs` | List, create, close, select tabs | `action`, `index?` |
| `browser_resize` | Resize browser window | `width`, `height` |

### Browser Management
| Tool | Purpose |
|------|---------|
| `browser_install` | Install browser if missing |

### PDF Generation (--caps=pdf)
| Tool | Purpose |
|------|---------|
| `browser_pdf_save` | Save page as PDF |

### Vision/Coordinate-based (--caps=vision)
| Tool | Purpose |
|------|---------|
| `browser_mouse_click_xy` | Click at coordinates |
| `browser_mouse_move_xy` | Move mouse to coordinates |
| `browser_mouse_drag_xy` | Drag between coordinates |
| `browser_mouse_down` | Press mouse button |
| `browser_mouse_up` | Release mouse button |
| `browser_mouse_wheel` | Scroll mouse wheel |

## Usage Pattern
```
1. browser_navigate → Go to URL
2. browser_snapshot → Get page structure with element refs
3. browser_click/type/fill_form → Interact using refs from snapshot
4. browser_snapshot → Capture new state after interaction
5. Repeat for each page/interaction
```

## Important Notes
- **ALWAYS call `browser_snapshot`** before any interaction to get element refs
- Element refs (e.g., `e15`) change after page updates - re-snapshot after navigation
- `ref` parameter is required for element interactions
- `element` parameter is optional (human-readable description for permission)
- Use `browser_wait_for` for waiting (text appear/disappear or time delay)
