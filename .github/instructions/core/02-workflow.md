# Workflow Pipeline

## Pipeline
```
User Steps → Verify MCP → Create Project (Scaffold) → Browse E2E → Scan DOM → Generate Page JSON → Validate → Generate Feature → Validate → Run POM → Generate Steps → Final Validate → Run Tests (MANDATORY) → Fix & Re-run if Failed
```

**⚠️ CRITICAL**: The pipeline is NOT complete until tests are executed. Validation alone is insufficient.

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
