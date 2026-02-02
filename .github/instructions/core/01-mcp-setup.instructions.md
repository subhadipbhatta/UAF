---
applyTo: src/**, tests/**, .github/workflows/**
---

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

## ⚠️ CRITICAL: Phased MCP Browsing Strategy

### Problem
Browsing entire E2E scenarios (10+ pages) in one MCP session exhausts context before Page JSON creation.

### Solution: Incremental Checkpoints

**Phase-Based Workflow:**
```
Phase 1: Login & Entry Point (Browse → Generate → Validate)
├─ Browse: Login page
├─ Create: login_page.json
├─ Validate: validate_file()
└─ ✅ Checkpoint saved

Phase 2: Core Flow Part 1 (Browse → Generate → Validate)
├─ Browse: 2-3 related pages
├─ Create: page1.json, page2.json, page3.json
├─ Validate: All created files
└─ ✅ Checkpoint saved

Phase 3: Core Flow Part 2...
Phase N: Cleanup & Final Actions...
```

### Implementation Rules

**1. Create TODO List FIRST** - Before any MCP browsing:
```python
manage_todo_list(operation="write", todoList=[
    {"id": 1, "title": "Phase 1: Browse Login", "description": "Navigate to login page and capture DOM", "status": "not-started"},
    {"id": 2, "title": "Phase 1: Create login_page.json", "description": "Generate Page JSON from captured data", "status": "not-started"},
    {"id": 3, "title": "Phase 1: Validate login_page.json", "description": "Run validate_file() on login page", "status": "not-started"},
    {"id": 4, "title": "Phase 2: Browse pages 2-4", "description": "Browse account/patient pages", "status": "not-started"},
    {"id": 5, "title": "Phase 2: Create page JSONs 2-4", "description": "Generate 3 Page JSONs", "status": "not-started"},
    # ... continue for all phases
])
```

**2. MAX 3 PAGES PER MCP SESSION** - Limit browsing to prevent context overflow

**3. IMMEDIATE ARTIFACT GENERATION** - Create Page JSONs right after browsing, not at the end

**4. PROGRESSIVE VALIDATION** - Validate each batch before continuing

**5. SNAPSHOT STORAGE** - Save MCP snapshots as reference:
```python
# Save snapshot for later reference
mcp_playwright_browser_snapshot(filename=f"phase1_login_page.md")
```

### Example: 24-Step Scenario Breakdown

**❌ WRONG (Dies at step 15, loses all data):**
```
Browse all 24 steps → Create all Page JSONs → Validate all → Generate POM → Test
```

**✅ CORRECT (Checkpoints preserve progress):**
```
Phase 1 (Steps 1-3): Login Flow
   → Browse login page
   → Create login_page.json
   → Validate
   → Mark phase 1 complete in TODO

Phase 2 (Steps 4-8): Account Creation
   → Browse account_list, new_account_form
   → Create 2 Page JSONs
   → Validate
   → Mark phase 2 complete

Phase 3 (Steps 9-14): Patient Details
   → Browse patient_detail, care_plan_pages
   → Create 3 Page JSONs
   → Validate

Phase 4 (Steps 15-20): Dashboard & Verification
   → Browse dashboard, verification pages
   → Create 2 Page JSONs
   → Validate

Final Phase: Generate POM → Create Steps → Run Tests
```

### Checkpoint Pattern

After each phase:
```python
# Update TODO
manage_todo_list(operation="write", todoList=[
    {"id": 1, "status": "completed", ...},
    {"id": 2, "status": "in-progress", ...}
])

# Validate what you created
result = validate_file("new_page.json")
if not result.is_valid:
    # Fix immediately before continuing
    fix_validation_errors()

# Confirm checkpoint
print(f"✅ Phase {phase_id} complete: {page_count} Page JSONs validated")

# ⚠️ DO NOT CLOSE BROWSER - Keep session for next phase
# Browser stays open to maintain login state and navigation context
```

### Browser Session Management

**CRITICAL: Keep browser open across all browsing phases**

```python
# ✅ CORRECT: Single browser session for all phases
mcp_playwright_browser_navigate(login_url)  # Phase 1
# ... browse, create JSONs, validate
# Browser stays open

mcp_playwright_browser_navigate(accounts_url)  # Phase 2
# ... browse, create JSONs, validate  
# Browser stays open

mcp_playwright_browser_navigate(patient_url)  # Phase 3
# ... browse, create JSONs, validate

# Only close after ALL browsing phases complete
mcp_playwright_browser_close()

# ❌ WRONG: Closing after each phase
mcp_playwright_browser_navigate(login_url)
# ... phase 1
mcp_playwright_browser_close()  # ❌ Don't do this

mcp_playwright_browser_navigate(accounts_url)  # Loses login state!
```

**Benefits of keeping browser open:**
- Maintains login/authentication state
- Preserves navigation context
- Faster browsing (no page reloads)
- Reduces MCP overhead

**Only close browser:**
- After completing ALL browsing phases
- Before final POM generation and testing

### Recovery Strategy

If process terminates mid-flow:
1. TODO list shows what's completed
2. Validated Page JSONs are saved
3. Resume from last checkpoint
4. No need to re-browse completed phases

### Scenario Size Guidelines

| Scenario Size | Strategy |
|---------------|----------|
| 1-5 steps | Single phase: Browse all → Create all JSONs |
| 6-15 steps | 2-3 phases: 3-5 pages per phase |
| 16-30 steps | 4-5 phases: Max 3 pages per phase |
| 30+ steps | 6+ phases: Max 2-3 pages per phase |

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
