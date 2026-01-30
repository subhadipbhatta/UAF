# Workflow Pipeline

## Pipeline
```
User Steps → Verify MCP → Create Project (Scaffold) → Browse E2E → Scan DOM → Generate Page JSON → Validate → Generate Feature → Validate → Run POM → Generate Steps → Final Validate → Run Tests
```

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
1. Use `browser_navigate` to open URL
2. Use `browser_snapshot` to capture page structure
3. Interact with elements using `browser_click`, `browser_fill_form`
4. Capture snapshot after each page transition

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

## Step 9: Run Tests
```powershell
$env:PYTHONPATH = "<FRAMEWORK_SRC_PATH>"; pytest <PROJECT_PATH>/tests/step_defs/<test_file>.py -v --tb=short
```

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

**Phase 5: Validate & Execute**
- `validate_project()` full validation
- Fix any errors/warnings → `06-test-debugging.md`
- Run tests

### Progress Tracking
```
✅ Project: Created & validated
✅ Browsed: Steps 1-15
✅ Page JSONs: 5 created, 5 validated
⏸️ Remaining: Steps 16-30
⏸️ Feature File: Pending
⏸️ Step Definitions: Pending
⏸️ Final Validation: Pending
```

## Required Inputs
| Input | Required | Default |
|-------|----------|---------|
| URL | Yes | - |
| Project Name | Yes | - |
| Environment | No | `qa` |
| Test Steps | Yes | - |
