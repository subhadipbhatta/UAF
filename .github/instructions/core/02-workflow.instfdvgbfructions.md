---
applyTo: src/projects/**/tests/**, src/projects/**/features/**, src/projects/**/pagejsons_playwright/**
description: This file defines the complete workflow pipeline for using MCP to create automated test artifacts, including critical rules and step-by-step instructions.
name: Workflow Pipeline Instructions
---

# Workflow Pipeline

## ⚠️ CRITICAL: All Work Done Directly By Main Agent

**The main agent (you) MUST do ALL work. NO subagents, NO delegation.**

**YOU (the main agent) perform ALL tasks directly:**
- You browse applications with MCP tools directly
- You create Page JSONs directly
- You generate features and step definitions directly
- You run tests and debug directly
- You NEVER use runSubagent tool
- You NEVER spawn additional agents
- You NEVER delegate tasks to other agents

**⚠️ CRITICAL: NO ARTIFACTS BEFORE PAGE JSONS COMPLETE**

**ABSOLUTELY FORBIDDEN: Generating artifacts before all Page JSONs exist**

❌ **DO NOT create these until ALL Page JSONs are done:**
- Feature files (.feature) - requires page structure knowledge
- Page Object Models - generated FROM Page JSONs
- Step definitions - imports POM methods (which don't exist yet)
- Test files - depends on all above artifacts

✅ **MANDATORY workflow:**
```
Phase 1: Browse pages 1-3 → Create 3 Page JSONs → Validate
Phase 2: Browse pages 4-5 → Create 2 Page JSONs → Validate
Phase 3: Browse pages 6-7 → Create 2 Page JSONs → Validate
✅ ALL 7 Page JSONs complete
→ NOW generate: Feature file → POM → Step definitions → Tests
```

**Reason:** Feature files need to reference pages. POM generator reads Page JSONs to create Python classes. Step definitions import those classes. The dependency chain is: Page JSON → POM → Steps → Tests. Breaking this order creates invalid code.

**⚠️ CRITICAL: Complete ALL Browsing Phases**

❌ **NEVER:**
- Stop browsing after 2-3 phases claiming "enough information"
- Assume remaining pages without browsing them
- Generate artifacts (features, POMs, steps) before ALL browsing is complete
- Close browser and make up locators for remaining pages

✅ **ALWAYS:**
- Browse EVERY page needed for ALL scenario steps
- Complete ALL planned phases before artifact generation
- Capture actual elements from live application only
- If scenario has 24 steps across 6 pages, browse ALL 6 pages

## Pipeline
```
User Steps → **ANALYZE STEPS (MANDATORY)** → Verify MCP → Create Project (Scaffold) → Browse E2E → Scan DOM → Generate Page JSON → Validate → Generate Feature → Validate → Run POM → Generate Steps → Final Validate → Run Tests (MANDATORY) → Fix & Re-run if Failed
```

**⚠️ CRITICAL**: 
1. **ANALYZE ALL STEPS FIRST** - Before ANY implementation, count and track all user-provided steps
2. The pipeline is NOT complete until ALL steps are implemented and tests pass
3. Partial implementation is NEVER acceptable

→ **See:** `07-scenario-coverage.md` for mandatory step tracking

## ⚠️ NO ARTIFACT COPYING (MANDATORY)

**NEVER copy artifacts from other projects.** Each project generates its own:

| Action | ❌ FORBIDDEN | ✅ REQUIRED |
|--------|--------------|-------------|
| Page JSON | Copy from other project | Browse app → Capture DOM → Create JSON |
| Locators | Reuse from similar project | Inspect live elements in target app |
| Features | Copy existing feature | Write from user's scenario |
| Step Defs | Copy from other project | Generate using Page Object methods |
| POMs | Use other project's POMs | Run POM generator for THIS project |

**Why:** Even similar apps have different DOM structures. Copied locators WILL fail.

**Correct flow:**
```
1. MCP browse → 2. DOM snapshot → 3. Create Page JSON (from snapshot) → 4. Generate POM
```

## Step 0: Plan Phases (NEW - MANDATORY FOR 6+ STEPS)

**Before any MCP browsing, analyze scenario and create phased TODO:**

```python
# Step 0.1: Analyze scenario
user_steps = parse_user_scenario()  # Count total steps
total_pages = estimate_page_count(user_steps)

# Step 0.2: Break into phases (max 3 pages per phase)
if total_pages <= 5:
    phases = [{"id": 1, "pages": ["all"], "steps": "1-{total}"}]
else:
    phases = [
        {"id": 1, "name": "Login & Entry", "pages": ["login"], "steps": "1-3"},
        {"id": 2, "name": "Account Creation", "pages": ["accounts_list", "new_account"], "steps": "4-8"},
        {"id": 3, "name": "Patient Details", "pages": ["patient_detail", "care_plan"], "steps": "9-15"},
        # ... continue based on scenario
    ]

# Step 0.3: Create TODO with detailed phases
manage_todo_list(operation="write", todoList=[
    # Phase 1
    {"id": 1, "title": "Phase 1: Browse Login Page", "description": "Navigate and capture login form DOM", "status": "not-started"},
    {"id": 2, "title": "Phase 1: Create login_page.json", "description": "Generate Page JSON from captured data", "status": "not-started"},
    {"id": 3, "title": "Phase 1: Validate", "description": "Run validate_file() and fix errors", "status": "not-started"},
    
    # Phase 2
    {"id": 4, "title": "Phase 2: Browse Account Pages", "description": "Browse accounts_list and new_account_form", "status": "not-started"},
    {"id": 5, "title": "Phase 2: Create Page JSONs", "description": "Generate 2 Page JSONs", "status": "not-started"},
    {"id": 6, "title": "Phase 2: Validate", "description": "Validate both Page JSONs", "status": "not-started"},
    
    # ... continue for all phases
    
    # Final phase
    {"id": 97, "title": "Generate POM", "description": "Run auto_pom_generator_playwright.py", "status": "not-started"},
    {"id": 98, "title": "Create Step Definitions", "description": "Write test_*_steps.py", "status": "not-started"},
    {"id": 99, "title": "Run Tests", "description": "Execute pytest and verify passing", "status": "not-started"},
])
```

**⚠️ CRITICAL RULES:**
- **DO NOT start browsing until TODO is created**
- **NEVER browse more than 3 pages in one phase**
- **ALWAYS validate Page JSONs before moving to next phase**
- **Update TODO status after each phase completion**

### Phase Execution Pattern

For each phase:
```python
# 1. Mark phase as in-progress
update_todo(phase_id, "in-progress")

# 2. Browse (max 3 pages) - browser stays open
mcp_navigate(url)
mcp_snapshot(filename)

# 3. Create Page JSONs immediately
create_page_json_from_snapshot()

# 4. Validate before continuing
result = validate_file(page_json)
if not result.is_valid:
    fix_errors_now()  # Don't proceed until valid

# 5. Mark phase complete
update_todo(phase_id, "completed")

# 6. Save checkpoint
print(f"✅ Phase {phase_id} complete: {page_count} Page JSONs validated")

# ⚠️ BROWSER STAYS OPEN - Do NOT close between phases
# Continue to next phase with same browser session
```

**Browser Management:**
- **Keep browser open** throughout all browsing phases (1-5)
- **Maintains state**: Login, navigation, session data
- **Only close** after completing final browsing phase

```python
# After final browsing phase (e.g., Phase 5)
print("✅ All browsing phases complete")
mcp_playwright_browser_close()  # Now close browser

# Continue with artifact generation
```

**Only proceed to next phase after current phase is marked complete.**

## Step 1: Verify MCP Setup
Ensure Playwright MCP is running before starting.
→ **See:** `01-mcp-setup.md`

## Step 2: Get or Create Project (REQUIRED)

**ALWAYS check if project exists first** using `get_or_create_project()`:

```python
from collab.ui.utils.project_scaffold import ProjectScaffold

scaffold = ProjectScaffold()

# RECOMMENDED: Safely handles existing projects
project_path, info = scaffold.get_or_create_project(
    project_name="my_project",
    base_url="https://example.com"
)

# Check project status
if info.exists:
    print(f"Using existing project: {info.page_json_count} page JSONs, "
          f"{info.feature_count} features")
else:
    print("Created new project")
```

### Handling Existing Projects

| Scenario | Agent Action |
|----------|--------------|
| Project doesn't exist | Create with `get_or_create_project()` |
| Project exists, valid | Use existing, continue with new artifacts |
| Project exists, partial | Use existing, add missing artifacts |
| Project exists, invalid | Validate and fix issues first |
| Project exists, **different URL** | Add new URL to project (see below) |

### Adding Different URL/App to Existing Project

When user provides a **different URL** for an existing project:

```python
# 1. Check if project exists
info = scaffold.get_project_info("my_project")

if info.exists:
    # 2. Add the new URL as environment config
    scaffold.add_environment(
        project_dir=info.path,
        environment="new_app",  # descriptive name
        base_url="https://different-url.example.com"
    )
    print(f"Added new URL to existing project")
    
    # 3. Create page JSONs with app prefix
    # e.g., newapp_login_page.json, newapp_dashboard_page.json
```

**Or manually add URL to config:**
```ini
# Edit: configuration/environments/qa.ini
[urls]
test.baseURI1.homepage = https://original-app.com
test.baseURI2.newapp = https://different-url.example.com
```

→ **See:** `03-project-setup.md` for full multi-URL/app guidance

### Check Project Status (Optional)
```python
# Get info without creating
info = scaffold.get_project_info("my_project")

if info.exists:
    print(f"Project exists at: {info.path}")
    print(f"Status: {info.status.value}")
    print(f"Page JSONs: {info.page_json_count}")
    print(f"Features: {info.feature_count}")
else:
    print("Project does not exist - will create")
```

### CLI Commands
```bash
# Check if project exists
python -m collab.ui.utils.project_scaffold.scaffold_manager info my_project

# Get or create (recommended)
python -m collab.ui.utils.project_scaffold.scaffold_manager get-or-create my_project https://example.com

# Force create (overwrites config files)
python -m collab.ui.utils.project_scaffold.scaffold_manager create my_project https://example.com --force
```

→ **See:** `03-project-setup.md` for full details

## Step 3: Browse E2E & Capture DOM

### 3.1 Navigation
| Tool | Usage | Example |
|------|-------|---------|
| `browser_navigate` | Open URL | `browser_navigate(url="https://example.com")` |
| `browser_navigate_back` | Go back | `browser_navigate_back()` |
| `browser_tabs` | Manage tabs | `browser_tabs(action="list")` |

### 3.2 Page Capture (REQUIRED before interactions)
| Tool | Usage | Example |
|------|-------|---------|
| `browser_snapshot` | Get page structure with element refs | `browser_snapshot()` |
| `browser_take_screenshot` | Capture visual | `browser_take_screenshot(fullPage=true)` |

### 3.3 Element Interactions
| Tool | Usage | Parameters |
|------|-------|------------|
| `browser_click` | Click element | `element`, `ref`, `doubleClick?` |
| `browser_type` | Type text (append) | `element`, `ref`, `text`, `submit?` |
| `browser_fill_form` | Fill multiple fields | `fields[]` |
| `browser_hover` | Hover over element | `element`, `ref` |
| `browser_select_option` | Select dropdown | `element`, `ref`, `values[]` |
| `browser_drag` | Drag and drop | `startRef`, `endRef` |
| `browser_press_key` | Press key | `key` (e.g., "Enter", "Tab") |
| `browser_file_upload` | Upload files | `paths[]` |

### 3.4 Waiting & Dialogs
| Tool | Usage | Parameters |
|------|-------|------------|
| `browser_wait_for` | Wait for condition | `time?`, `text?`, `textGone?` |
| `browser_handle_dialog` | Handle alert/confirm | `accept`, `promptText?` |

### 3.5 Advanced Tools
| Tool | Usage | Parameters |
|------|-------|------------|
| `browser_evaluate` | Execute JavaScript | `function` |
| `browser_run_code` | Run Playwright code | `code` |
| `browser_console_messages` | Get console output | `level?` |
| `browser_network_requests` | List network calls | `includeStatic?` |
| `browser_resize` | Resize window | `width`, `height` |

### 3.6 Typical E2E Browsing Flow
```
1. browser_navigate(url="https://app.example.com")
2. browser_snapshot()                              # Get element refs (e.g., e15, e23)
3. browser_click(element="Login button", ref="e15")
4. browser_snapshot()                              # Re-capture after navigation
5. browser_type(element="Username field", ref="e23", text="user@example.com")
6. browser_type(element="Password field", ref="e24", text="password123")
7. browser_click(element="Submit button", ref="e30")
8. browser_wait_for(text="Dashboard")              # Wait for page load
9. browser_snapshot()                              # Capture new page
10. browser_take_screenshot(fullPage=true)         # Visual reference
```

### 3.7 Important Rules
- **ALWAYS call `browser_snapshot`** before ANY interaction
- Element refs (e.g., `e15`) **change after page updates** - re-snapshot after navigation
- `ref` parameter is **REQUIRED** for element interactions
- `element` parameter is optional (human-readable description)
- Use `browser_wait_for(text="...")` instead of fixed delays when possible

→ **See:** `01-mcp-setup.md` for complete tool reference

## Step 4: Generate Page JSON
Create Page JSON for each captured page.
→ **See:** `04-page-json-format.md` for structure, element types, actions

**Location:** `<PROJECT_PATH>/pagejsons_playwright/<page_name>.json`

**Validate after creation:**
```python
from collab.ui.utils.project_scaffold import validate_file

result = validate_file(f"{project_path}/pagejsons_playwright/login_page.json")
if not result.is_valid:
    print(result.errors)  # Fix before continuing
```

## Step 5: Run POM Generator
Generate Page Objects from Page JSONs.

```bash
cd <PROJECT_PATH>
python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
```

**Output:** `<PROJECT_PATH>/pageobjects/pw_pages/<PageName>.py`

## Step 6: Generate Feature File
Create BDD feature file with Gherkin syntax.
→ **See:** `05-bdd-generation.md` for format

**Location:** `<PROJECT_PATH>/features/<feature_name>.feature`

## Step 7: Generate Step Definitions
Create step definition file importing generated Page Objects.
→ **See:** `05-bdd-generation.md` for template

**Location:** `<PROJECT_PATH>/tests/step_defs/test_<feature>_steps.py`

## Step 8: Final Validation
```python
from collab.ui.utils.project_scaffold import validate_project

result = validate_project(project_path)
print(result.summary())  # "Validation PASSED: 0 errors, 0 warnings"
```

### Handle Validation Errors (If Any)
If `validate_project()` returns errors, **fix them before running tests**:

```python
if not result.is_valid:
    for error in result.errors:
        print(f"ERROR: {error}")
    # Follow error-specific fixes below
```

| Error Type | Example | Fix Action |
|------------|---------|------------|
| `page_json` | "Invalid elementType 'Buton'" | Fix typo in Page JSON, re-validate |
| `page_json_schema` | "Missing required key: pageName" | Add missing keys to Page JSON |
| `python_syntax` | "SyntaxError in LoginPage.py" | Regenerate POM or fix manually |
| `method_ref` | "Method 'click_btn_save' not found" | Check Page JSON element name, regenerate POM |
| `directory` | "Missing directory: pageobjects" | Run scaffold or create manually |
| `file_not_found` | "Missing: conftest.py" | Run scaffold to create missing files |
| `feature_syntax` | "Invalid Gherkin syntax" | Fix feature file format |

**Fix Loop:**
```
Validation Error → Identify Error Type → Fix Source File → Re-validate → Repeat until PASSED
```

→ **See:** `06-test-debugging.md` for detailed error fixes

## Step 9: Run Tests (MANDATORY)
**⚠️ NEVER skip this step - artifact generation is NOT complete until tests are executed.**

```powershell
# PowerShell (Windows)
$env:PYTHONPATH = "<FRAMEWORK_SRC_PATH>"; pytest <PROJECT_PATH>/tests/step_defs/<test_file>.py -v --tb=short
```

**Example:**
```powershell
$env:PYTHONPATH = "c:\Users\PawanKumarSingh\Desktop\sfAgent\hcsc_simplified\src"; pytest tests/step_defs/test_my_feature_steps.py -v --tb=short
```

## Step 10: Handle Test Failures
If tests fail, the agent MUST:

1. **Analyze pytest output** - identify specific failures
2. **Categorize the failure**:
   - Locator issue → Update page JSON, regenerate POM
   - Step logic issue → Fix step definition
   - Missing element → Add to page JSON, regenerate POM
   - Timing issue → Add/adjust waitAction in page JSON
3. **Fix and re-run**:
   ```python
   # After fixing page JSON
   python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
   
   # Re-run tests
   pytest tests/step_defs/<test_file>.py -v --tb=short
   ```
4. **Document blocking issues** - If failure is due to external factors (MFA, network, env):
   - Note the blocking issue
   - Provide workaround if possible
   - Tests should pass once blocker is resolved

---

## Quick Reference: File Locations
| Artifact | Location |
|----------|----------|
| Page JSON | `<PROJECT>/pagejsons_playwright/<page>.json` |
| Page Objects | `<PROJECT>/pageobjects/pw_pages/<Page>.py` |
| Feature Files | `<PROJECT>/features/<feature>.feature` |
| Step Definitions | `<PROJECT>/tests/step_defs/test_<feature>_steps.py` |

## Quick Reference: Instruction Files
| Topic | File |
|-------|------|
| MCP Setup | `01-mcp-setup.md` |
| Project Structure | `03-project-setup.md` |
| Page JSON Format | `04-page-json-format.md` |
| Feature & Steps | `05-bdd-generation.md` |
| Debugging | `06-test-debugging.md` |
| **Scenario Coverage** | `07-scenario-coverage.md` (**MANDATORY**) |

---

## Context Management for Large Scenarios (30+ Steps)

### Phase-Based Execution
For scenarios with many steps (30+), execute in phases:

**Phase 1: Project Setup**
- Create project using `ProjectScaffold.create_project()` → `03-project-setup.md`
- Validates directory structure automatically

**Phase 2: Browsing & Page JSON (Steps 1-15)**
- Browse first half of user steps
- Capture DOM with `browser_snapshot`
- Create page JSONs → `04-page-json-format.md`
- `validate_file()` each page JSON
- Save progress

**Phase 3: Browsing & Page JSON (Steps 16-30+)**
- Resume browsing remaining steps
- Capture DOM for remaining pages
- Create remaining page JSONs → `04-page-json-format.md`
- `validate_file()` each page JSON
- Complete all page captures

**Phase 4: Generate Artifacts**
- Run POM generator → `05-bdd-generation.md`
- Generate feature file (all steps) → `05-bdd-generation.md`
- `validate_file()` the feature file
- Generate step definitions → `05-bdd-generation.md`

**Phase 5: Validate & Execute (MANDATORY)**
- `validate_project()` full validation
- Fix any errors/warnings → `06-test-debugging.md`
- **Run tests (NEVER SKIP)**
- If tests fail: analyze, fix, re-run
- Document blocking issues if any

### Progress Tracking
```
✅ Project: Created & validated
✅ Browsed: Steps 1-15
✅ Page JSONs: 5 created, 5 validated
⏸️ Remaining: Steps 16-30
⏸️ Feature File: Pending
⏸️ Step Definitions: Pending
⏸️ Final Validation: Pending
⏸️ Test Execution: Pending (MANDATORY)
⏸️ Test Fixes: Pending (if needed)
```

## Required Inputs
| Input | Required | Default |
|-------|----------|---------|
| URL | Yes | - |
| Project Name | Yes | - |
| Environment | No | `qa` |
| Test Steps | Yes | - |
