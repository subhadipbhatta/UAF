# Playwright BDD Test Automation Instructions

## 🚨 CRITICAL: Common Failure Points Checklist

**Before ANY test execution, verify ALL of these:**

### 1. Project Setup
- [ ] Project created in `src/projects/` (NOT qa/ or other folder)
- [ ] Conftest.py copied from working project:
  - Salesforce: `src/projects/salesforce_health_crm/tests/conftest.py`
  - Web: `src/projects/booksdemo/tests/conftest.py`

### 2. Page JSONs
- [ ] ALL pages browsed with MCP (NO manual creation)
- [ ] ALL Page JSONs validated with `validate_file()`
- [ ] RadioButton uses `selectRadioButton` not `click`
- [ ] ComboBox uses `click` not `selectByLabel`

### 3. POM Generation
- [ ] Run from project directory: `cd <PROJECT_PATH>`
- [ ] POM generator path: `src/collab/ui/utils/pom_generator/auto_pom_generator_playwright.py`
- [ ] ALL 7+ POMs generated successfully

### 4. POM Method Verification (CRITICAL!)
- [ ] **READ generated POM files** - NEVER assume method names
- [ ] Verify prefixes: `select_radio_rb_*`, `click_cmb_*`, `input_text_tb_*`
- [ ] Check dynamic methods: `*_dynamic(param)` suffix
- [ ] Example: `select_radio_rb_person_account_radio` NOT `select_radio_person_account_radio`

### 5. Step Definitions
- [ ] Import paths: `from projects.<project>.pageobjects.pw_pages.<Page> import <Page>`
- [ ] Feature path: `scenarios('../features/<file>.feature')` 
- [ ] NO hardcoded locators (page.get_by_role, page.locator, etc.)
- [ ] Use POM methods ONLY

### 6. Test Execution
- [ ] Set location FIRST: `Set-Location <PROJECT_PATH>`
- [ ] Set PYTHONPATH: `$env:PYTHONPATH = "<SRC_PATH>"`
- [ ] Run from project directory
- [ ] Feature file in `features/` folder (NOT `tests/features/`)

**→ For detailed troubleshooting, see:** `.github/instructions/QUICK_TROUBLESHOOTING.md`

## Instruction Index
This repository uses a modular instruction system. Before performing tasks, reference the relevant logic in `.github/instructions/`:

### Core Framework (Always Load)
- **01-mcp-setup.instructions.md** - MCP server configuration, phased browsing strategy for 6+ step scenarios, browser session management
- **02-workflow.instructions.md** - End-to-end workflow pipeline, phase planning, TODO tracking, checkpoint management
- **03-project-setup.instructions.md** - Project scaffolding, directory structure, environment configuration, validation
- **04-page-json-format.instructions.md** - Page JSON schema, element types, locator formats, validation rules
- **05-bdd-generation.instructions.md** - Feature file creation, Gherkin scenarios, step definition patterns
- **06-test-debugging.instructions.md** - Validation error fixes, test execution, debugging strategies
- **07-scenario-coverage.instructions.md** - Complete scenario coverage verification, step mapping analysis

### Web Module (Generic Web Apps)
- **01-browsing.instructions.md** - Web application E2E browsing patterns, DOM capture, snapshot strategies
- **02-page-json.instructions.md** - Web locator strategies (data-testid, id, role), element identification
- **03-step-definitions.instructions.md** - Web step implementation, page object usage, assertion patterns

### Salesforce Module (Salesforce/Lightning Apps)
- **01-locator-strategies.instructions.md** - Sibling/child-first approach, Lightning-specific locators, dynamic element handling
- **02-wait-strategy.instructions.md** - Element-based waits (NO networkidle), Lightning component loading patterns
- **03-page-json-patterns.instructions.md** - Salesforce Page JSON examples, Lightning component patterns
- **04-step-definitions.instructions.md** - Salesforce step implementation, dynamic element handling, wait strategies

**Mandatory Rule:** If the task involves 6+ steps, you MUST follow the "Phased MCP Browsing Strategy" defined in `core/01-mcp-setup.instructions.md`.

---

## 🚨 MANDATORY: MCP BROWSING REQUIRED (CRITICAL RULE)

**YOU MUST BROWSE THE LIVE APPLICATION USING MCP-SERVER BEFORE CREATING ANY PAGE JSON FILES.**

### ❌ ABSOLUTELY FORBIDDEN:
- Creating Page JSONs manually or from assumptions
- Copying Page JSONs from other projects
- Reusing locators from existing projects
- Guessing element types or locator values
- Using generic/template Page JSONs
- Creating "simplified placeholder" or "pattern-based" Page JSONs without MCP browsing
- Skipping MCP browsing due to "lengthy conversation" or time constraints
- Fast-tracking by creating Page JSONs based on "standard patterns"
- Creating Page JSONs and saying "actual locators can be refined during test execution"
- Creating "simplified feature file" that reduces scenario scope from original requirements
- Generating partial artifacts saying "this will establish a working foundation that can be extended"
- Skipping scenario steps because "not all pages have been browsed yet"

**⚠️ IF CONVERSATION GETS LENGTHY:** Continue browsing in phases. Do NOT create placeholders. Do NOT reduce scenario scope. Each Page JSON MUST come from live DOM inspection.

### ✅ MANDATORY WORKFLOW:
1. **FIRST:** Use MCP-server to browse the live application
2. **CAPTURE:** Get actual DOM snapshots of each page
3. **INSPECT:** Identify real element locators from the browser
4. **GENERATE:** Create Page JSONs from captured DOM data only

### Why MCP Browsing is Mandatory:
- **Locators vary** between applications (even similar apps have different IDs/classes)
- **Element types must be accurate** (validator will reject wrong types)
- **Required fields** (like `operation`) come from browsing framework
- **Manual creation WILL FAIL validation** and cause test failures

### 🚨 ABSOLUTELY FORBIDDEN - NO ARTIFACTS BEFORE PAGE JSONS:
**YOU MUST NOT generate ANY of these artifacts until ALL Page JSONs are created from live browsing:**

❌ **FORBIDDEN before Page JSONs complete:**
- Feature files (.feature)
- Page Object Models (POM classes)
- Step definitions (*_steps.py)
- Test files

✅ **MANDATORY sequence:**
1. Browse live application with MCP (ALL pages needed)
2. Create Page JSONs from browsed DOM data (ALL pages)
3. Validate all Page JSONs
4. ONLY THEN generate: Feature → POM → Step Definitions → Tests

**Reason:** Feature files need page structure context. POMs are generated FROM Page JSONs. Step definitions import POM methods. Creating these artifacts before Page JSONs exist will result in invalid code.

## 🚨 MCP Browsing: Use Phased Approach (CRITICAL FOR 6+ STEPS)

**Problem:** Browsing entire E2E flows exhausts context before Page JSON creation.

**Solution:** Break into phases with checkpoints AND track ALL scenario steps in TODO.

### Step 0: Analyze & Map ALL Scenario Steps (MANDATORY)

**Before any browsing, create comprehensive TODO covering:**
1. **Browsing Phases** - Group steps by page (max 2-3 pages per phase)
2. **Page JSON Creation** - One TODO per page
3. **Validation** - One TODO per phase
4. **Step Implementation** - Track every scenario step (even if no new page needed)
5. **Final Artifacts** - Feature file, POM, Step definitions, Tests

**Example Mapping for 24-step scenario:**
```
Steps 1-2 (Login) → Page: login_page.json
Steps 3-4 (Accounts list, New button) → Page: accounts_list_page.json
Steps 4 (Select type) → Page: new_account_modal_page.json
Steps 5-10 (Form fields, Save) → Page: patient_form_page.json
Steps 11-13 (Verify, Search, Open) → Use existing: accounts_list_page.json, patient_detail_page.json
Steps 14-19 (Care plan creation) → Page: care_plan_form_page.json
Steps 20 (Verify in record) → Use: patient_detail_page.json
Steps 21-23 (Dashboard verification) → Page: dashboard_page.json
Step 24 (Delete) → Use: patient_detail_page.json or actions menu
```

**Result:** 6-8 unique pages for 24 steps (not 24 pages!)

### Phased Browsing Strategy

**⚠️ CRITICAL: NEVER ASSUME COMPLETION AFTER FEW PHASES**

❌ **ABSOLUTELY FORBIDDEN:**
- Stopping browsing after 2-3 phases and assuming you have "enough information"
- Assuming remaining pages are "similar" without browsing them
- Generating artifacts before ALL phases are complete
- Skipping dashboard, deletion, or verification pages
- Making up locators for unbrowsed pages

✅ **MANDATORY:**
- Complete ALL planned phases before generating any artifacts
- Browse EVERY page needed for ALL scenario steps
- Capture actual DOM elements from live application
- Generate Page JSONs ONLY from browsed pages

| Scenario Size | Strategy | Pages per Phase | Example TODO Count |
|---------------|----------|-----------------|-------------------|
| 1-5 steps | Single phase: Browse all → Create all JSONs | All pages | 8-10 TODOs |
| 6-15 steps | 2-3 phases: Browse→Create→Validate per phase | 2-3 pages | 15-20 TODOs |
| 16-30 steps | 4-6 phases: Browse→Create→Validate per phase | 2-3 pages | 25-35 TODOs |
| 30+ steps | 6-10 phases: Browse→Create→Validate per phase | 2-3 pages | 40-60 TODOs |

### MANDATORY Workflow for Large Scenarios

```
❌ WRONG (Missing steps, incomplete TODO):
TODO: Phase 1-5 browsing only (15 items)
Result: Steps 14-24 not tracked, care plan & dashboard pages missing

✅ CORRECT (All steps tracked):
TODO: 30-35 items covering:
  - Setup (1 item)
  - Phase 1: Login browsing + JSON + validation (3 items)
  - Phase 2: Accounts browsing + JSON + validation (3 items)
  - Phase 3: Patient form browsing + JSON + validation (3 items)
  - Phase 4: Care plan browsing + JSON + validation (3 items)
  - Phase 5: Dashboard browsing + JSON + validation (3 items)
  - Feature file generation (1 item)
  - POM generation (1 item)
  - Step definitions (1 item covering ALL 24 steps)
  - Validation (1 item)
  - Test execution (1 item)
  - Debugging (1 item)

Phase 1: Browse login → Create login_page.json → Validate → ✅ Checkpoint
Phase 2: Browse accounts → Create accounts_list_page.json → Validate → ✅ Checkpoint  
Phase 3: Browse form → Create patient_form_page.json → Validate → ✅ Checkpoint
Phase 4: Browse care plan → Create care_plan_form_page.json → Validate → ✅ Checkpoint
Phase 5: Browse dashboard → Create dashboard_page.json → Validate → ✅ Checkpoint
Final: Generate Feature (all 24 steps) → Generate POM → Create Step Defs (all steps) → Run Tests
```

**CRITICAL: Step Definitions Coverage**
- Feature file MUST include ALL 24 original scenario steps
- Step definitions MUST implement ALL steps (even if 5 steps use same page)
- One step definition can handle multiple similar steps (e.g., "enter X" pattern)
- Verification steps need assertions but might not need new pages

### Implementation Steps

**ALWAYS (for scenarios with 6+ steps):**

1. **Create TODO First** - Before any browsing:
   ```python
   manage_todo_list(operation="write", todoList=[
       {"id": 1, "title": "Phase 1: Browse Login", "status": "not-started"},
       {"id": 2, "title": "Phase 1: Create Page JSON", "status": "not-started"},
       {"id": 3, "title": "Phase 1: Validate", "status": "not-started"},
       {"id": 4, "title": "Phase 2: Browse Pages 2-4", "status": "not-started"},
       # ... all phases
   ])
   ```

2. **Browse in Small Batches** - Max 3 pages per phase

3. **Generate Page JSONs Immediately** - After browsing, before next phase

4. **Validate Before Continuing** - Run `validate_file()` on each JSON

5. **Mark Phase Complete** - Update TODO status

6. **Keep Browser Open** - DO NOT close browser between phases

7. **NEVER Generate Artifacts Until ALL Browsing Complete** - Do not start feature/POM/step generation until every phase is done

### Browser Session Management

**⚠️ CRITICAL: Keep browser open across all browsing phases**

```python
# ✅ CORRECT
mcp_playwright_browser_navigate(url)  # Phase 1: Login
# Create login_page.json, validate

# Browser stays open - maintains login state
mcp_playwright_browser_navigate(url)  # Phase 2: Accounts  
# Create account pages, validate

# Browser stays open
mcp_playwright_browser_navigate(url)  # Phase 3: Forms
# Create form pages, validate

# Only close after ALL browsing complete
mcp_playwright_browser_close()
```

**Benefits:**
- Maintains authentication/login state
- Preserves session data and cookies
- Faster navigation between phases
- No need to re-login for each phase

### Recovery from Interruption

If process terminates:
- ✅ TODO shows completed phases
- ✅ Validated Page JSONs are saved
- ✅ Resume from last checkpoint
- ✅ No re-browsing of completed phases needed

→ **See:** `.github/instructions/core/01-mcp-setup.instructions.md` for detailed phased browsing patterns and examples
→ **See:** `.github/instructions/core/02-workflow.instructions.md` for Step 0 phase planning integration

## ⚠️ NO ARTIFACT COPYING (CRITICAL RULE)

**NEVER copy artifacts from other projects.** Each project MUST generate its own artifacts fresh:

| ❌ FORBIDDEN | ✅ REQUIRED |
|--------------|-------------|
| Copy Page JSONs from other projects | Browse app with MCP, capture DOM |
| Reuse locators from existing projects | Inspect actual elements in live app |
| Copy feature/step files | Generate from user scenario |
| Use other POMs as templates | Run POM generator after Page JSON |

**Every artifact MUST come from:**
1. **Live E2E browsing of the target application using MCP-server (MANDATORY)**
2. DOM snapshot inspection of actual pages
3. User-provided scenario steps

**Reason:** Locators differ between apps. Copied artifacts WILL fail.

---

## Framework Tools

### Project Scaffold (REQUIRED)
**ALWAYS check if project exists first** - use `get_or_create_project()`:

**⚠️ CRITICAL: Projects MUST be created in `src/projects/` folder**
- Do NOT pass `output_dir` parameter (defaults to `src/projects/`)
- Do NOT pass 'qa' or environment name as third positional argument (that's `output_dir`!)
- Use named parameter `environment="qa"` for environment config, not folder location

```python
from collab.ui.utils.project_scaffold import ProjectScaffold

scaffold = ProjectScaffold()

# RECOMMENDED: Handles existing projects safely
# Do NOT pass output_dir to create in src/projects/ (default location)
project_path, info = scaffold.get_or_create_project(
    project_name="my_project",
    base_url="https://example.com",
    environment="qa"  # This is the environment config, not the folder location
)

# Check project status
if info.exists:
    print(f"Using existing project: {info.page_json_count} page JSONs")
else:
    print("Created new project")
```

### Existing Project Detection
```python
# Check if project exists without creating
info = scaffold.get_project_info("my_project")

if info.exists:
    print(f"Status: {info.status.value}")  # EXISTS_VALID, EXISTS_PARTIAL, EXISTS_INVALID
    print(f"Artifacts: {info.page_json_count} page JSONs, {info.feature_count} features")
```

### Conftest.py Setup (MANDATORY)
**After creating project with scaffold, ALWAYS copy working conftest.py:**

```python
import shutil
from pathlib import Path

# For Salesforce projects
source_conftest = Path("src/projects/salesforce_health_crm/tests/conftest.py")

# For web projects  
# source_conftest = Path("src/projects/booksdemo/tests/conftest.py")

dest_conftest = Path(f"src/projects/{project_name}/tests/conftest.py")
shutil.copy(source_conftest, dest_conftest)
print(f"Copied conftest.py to {dest_conftest}")
```

**Why this is required:**
- ProjectScaffold generates basic conftest.py with wrong ConfigReader usage
- Copying from working project ensures correct fixtures
- Salesforce projects need persistent browser context handling
- Web projects need standard browser/page fixtures

**Source Projects:**
- **Salesforce:** Copy from `salesforce_health_crm/tests/conftest.py`
- **Web:** Copy from `booksdemo/tests/conftest.py`

### Adding Different URL/App to Existing Project
When user provides a **different URL** for an existing project:

```python
# Check if project exists
info = scaffold.get_project_info("my_project")

if info.exists:
    # Add new URL as environment
    scaffold.add_environment(
        project_dir=info.path,
        environment="new_app",
        base_url="https://different-url.com"
    )
    # Create page JSONs with prefix: newapp_login_page.json
```

**Or add URL to existing config manually:**
```ini
# configuration/environments/qa.ini
[urls]
test.baseURI1.homepage = https://original.com
test.baseURI2.newapp = https://different-url.com
```

**Naming for multi-app projects:**
- Page JSONs: `<app>_<page>_page.json`
- Features: `<app>_<feature>.feature`
- Steps: `test_<app>_<feature>_steps.py`

### Artifact Validation (ALWAYS validate after generation)
Validate all generated artifacts using the validation tools:

```python
from collab.ui.utils.project_scaffold import validate_project, validate_file

# Validate entire project
result = validate_project("src/projects/my_project")

# Validate single file (page JSON, feature file, etc.)
result = validate_file("src/projects/my_project/pagejsons_playwright/login_page.json")
```

→ **See:** `.github/instructions/core/03-project-setup.instructions.md` for detailed project structure and configuration

## Module Loading Strategy

### Context Detection
Load modules based on URL/task context:
- **Core**: Always loaded (essential setup, workflow, formats)
- **Web**: Load for generic web apps (non-Salesforce)
- **Salesforce**: Load for Salesforce/Lightning URLs (*.salesforce.com, *.force.com)

### Module Paths
```
.github/instructions/
├── core/           # Always load
│   ├── 01-mcp-setup.md
│   ├── 02-workflow.md
│   ├── 03-project-setup.md
│   ├── 04-page-json-format.md
│   ├── 05-bdd-generation.md
│   ├── 06-test-debugging.md
│   └── 07-scenario-coverage.md
├── web/            # Load for non-Salesforce
│   ├── 01-browsing.md
│   ├── 02-page-json.md
│   └── 03-step-definitions.md
└── salesforce/     # Load for Salesforce
    ├── 01-locator-strategies.md
    ├── 02-wait-strategy.md
    ├── 03-page-json-patterns.md
    └── 04-step-definitions.md
```

## Context Loading Rules

### When URL contains `salesforce.com` or `force.com`:
→ Load: `core/*` + `salesforce/*`

### When URL is any other web application:
→ Load: `core/*` + `web/*`

### When no URL specified:
→ Load: `core/*` only (ask for URL)

## Agent Implementation Rules

### ⚠️ CRITICAL: NO SUBAGENTS - All Work Done Directly

**The main agent MUST perform ALL tasks. NEVER use runSubagent tool.**

**ALL test automation work is done directly by you (the main agent):**
- ✅ You browse applications directly with MCP tools
- ✅ You create Page JSONs directly
- ✅ You generate features and step definitions directly  
- ✅ You run tests and debug directly
- ❌ You NEVER delegate to subagents
- ❌ You NEVER spawn additional agents
- ❌ You NEVER use runSubagent tool

### Manual Context Loading
For context access in workflow:

```python
from collab.ui.utils.instruction_loader import load_instructions_for_url

# Load instructions for specific URL type
context = load_instructions_for_url("https://example.salesforce.com")
# Returns compiled text from core/ + salesforce/ modules

# Or get specific module
loader = InstructionLoader()
core_instructions = loader.load_module("core")  # Dict of filename -> content
web_instructions = loader.load_module("web")
sf_instructions = loader.load_module("salesforce")

# Get full context (all modules)
full_context = loader.get_full_context()
```

### Available Modules
Query available instruction modules:

```python
loader = InstructionLoader()
modules = loader.list_available_modules()  # ['core', 'web', 'salesforce']

# Get files in specific module
core_files = loader.get_module_files("core")
# ['01-mcp-setup.md', '02-workflow.md', ...]
```

## Quick Reference

### Core (Always)
- MCP setup and verification
- Workflow pipeline for 30+ steps
- Project structure
- Page JSON format
- BDD generation
- Test debugging

→ **See:** `.github/instructions/core/04-page-json-format.instructions.md` for Page JSON schema and validation
→ **See:** `.github/instructions/core/05-bdd-generation.instructions.md` for feature file and step definition patterns
→ **See:** `.github/instructions/core/06-test-debugging.instructions.md` for detailed validation error fixes

### Web Module
- Generic locator strategies (data-testid, id, role)
- Standard wait patterns
- Common web patterns

→ **See:** `.github/instructions/web/01-browsing.instructions.md` for web-specific MCP browsing
→ **See:** `.github/instructions/web/02-page-json.instructions.md` for web locator patterns
→ **See:** `.github/instructions/web/03-step-definitions.instructions.md` for web step implementation

### Salesforce Module
- Sibling/child first locator approach
- NO networkidle (element-based waits only)
- Lightning-specific patterns
- Dynamic component handling

→ **See:** `.github/instructions/salesforce/01-locator-strategies.instructions.md` for Salesforce locator patterns
→ **See:** `.github/instructions/salesforce/02-wait-strategy.instructions.md` for Lightning wait handling
→ **See:** `.github/instructions/salesforce/03-page-json-patterns.instructions.md` for Salesforce Page JSON examples
→ **See:** `.github/instructions/salesforce/04-step-definitions.instructions.md` for Salesforce step implementation

## Agent Behavior

### Code-Only Approach
- Generate code artifacts only
- NO documentation files
- NO README generation
- NO markdown explanations in files
- Focus on: Page JSON, Feature files, Step definitions, POM

### Large Scenario Support (30+ Steps)
- Execute in phases (see phased browsing section above)
- Track completion with TODO list
- Resume from checkpoints on interruption

### Artifact Generation Order
1. **MANDATORY FIRST STEP: Browse Live App with MCP-server** - Capture DOM, identify locators
2. **Create Project**: Use `ProjectScaffold.create_project()` - validates automatically
3. **Page JSONs**: Generate ONLY from MCP browsing data, then `validate_file()` each
4. **Feature file**: Complete BDD scenarios
5. **POM generation**: Run `auto_pom_generator_playwright.py write`
6. **Step definitions**: Import page objects, **verify method names from generated POM**
7. **Final Validation**: Run `validate_project()` before test execution
8. **Run Tests (MANDATORY)**: Execute pytest and verify results

**⚠️ CRITICAL: Steps 1-3 MUST complete BEFORE steps 4-8. You CANNOT:**
- Create feature files without Page JSONs (no page context)
- Generate POMs without Page JSONs (POMs are generated FROM JSONs)
- Write step definitions without POMs (steps import POM methods)
- Create valid Page JSONs without MCP browsing (locators must be real)

**DO NOT proceed to step 4 until ALL Page JSONs for ALL scenario pages are created and validated.**

### Dynamic Element Naming (CRITICAL)
When creating Page JSON with dynamic elements:
- The POM generator adds `_dynamic` suffix automatically when `isDynamic: true`
- **DO NOT** include `_dynamic` in `elementName` - it will result in double suffix

```json
// ✅ CORRECT
{"elementName": "account_link", "isDynamic": true}
// → Method: click_link_account_link_dynamic(param)

// ⚠️ WRONG - causes _dynamic_dynamic
{"elementName": "account_link_dynamic", "isDynamic": true}
// → Method: click_link_account_link_dynamic_dynamic(param)
```

**Always check generated Page Object to confirm exact method names before writing step definitions.**

### POM Method Name Verification (CRITICAL)
**BEFORE writing step definitions, ALWAYS verify generated POM method names:**

```python
# After POM generation, read the generated file to get EXACT method names
from pathlib import Path

pom_file = Path("src/projects/my_project/pageobjects/pw_pages/LoginPage.py")
print(pom_file.read_text())  # Read and verify method names
```

**Common naming patterns:**
- TextBox: `input_text_tb_<element_name>`, `get_value_tb_<element_name>`
- Button: `click_btn_<element_name>`
- Link: `click_link_<element_name>` (or `click_link_<element_name>_dynamic(param)` for dynamic)
- RadioButton: `select_radio_rb_<element_name>` (NOT `select_radio_<element_name>`)
- ComboBox: `click_cmb_<element_name>` (NOT `click_cbox_<element_name>`)
- Tab: `click_tab_<element_name>`
- Label: `is_present_lb_<element_name>` (or `is_present_lb_<element_name>_dynamic(param)`)

**Dynamic elements add `_dynamic` suffix automatically:**
```json
{"elementName": "account_link", "isDynamic": true}
// → Method: click_link_account_link_dynamic(account_name)
```

**NEVER assume method names - always verify from generated POM!**

### Test Execution (MANDATORY)
**ALWAYS run tests after generating all artifacts** - never skip this step:

```powershell
# After generating artifacts, ALWAYS execute tests
# PowerShell (Windows):

# STEP 1: Navigate to project directory (MANDATORY)
Set-Location "<PROJECT_PATH>"

# STEP 2: Set PYTHONPATH
$env:PYTHONPATH = "<FRAMEWORK_SRC_PATH>"

# STEP 3: Run tests
pytest tests/step_defs/<test_file>.py -v --tb=short

# If tests fail:
# 1. Analyze error output
# 2. Fix page JSONs, locators, or step definitions
# 3. Regenerate POM if page JSON changed
# 4. Re-run tests until passing or identify blocking issues
```

### Test Execution Command

**⚠️ CRITICAL: Test Execution Checklist**
Before running pytest, verify:
1. ✅ Feature file exists in `features/` folder (NOT `tests/features/`)
2. ✅ Feature path in step definitions: `scenarios('../features/<file>.feature')`
3. ✅ Import paths use `projects.<project_name>.pageobjects.pw_pages.<PageName>`
4. ✅ Conftest.py copied from working project (salesforce_health_crm or booksdemo)
5. ✅ POM method names verified from generated files
6. ✅ Current directory is project root (cd to project before pytest)

**PowerShell (Windows):**
```powershell
# ALWAYS navigate to project directory FIRST
cd "<PROJECT_PATH>"

# Set PYTHONPATH to framework src directory
$env:PYTHONPATH = "<FRAMEWORK_SRC_PATH>"

# Run tests from project root
pytest tests/step_defs/<test_file>.py -v --tb=short
```

**Example:**
```powershell
# Navigate to project
cd "c:\Users\PawanKumarSingh\sfd\hcsc_simplified\src\projects\salesforce_health_crm11"

# Set PYTHONPATH
$env:PYTHONPATH = "c:\Users\PawanKumarSingh\sfd\hcsc_simplified\src"

# Run test
pytest tests/step_defs/test_patient_care_plan_management_steps.py -v --tb=short
```

**Common Test Execution Errors:**

| Error | Cause | Fix |
|-------|-------|-----|
| `ModuleNotFoundError: No module named 'pageobjects'` | Import path missing `projects.<name>` prefix | Change to `from projects.<project>.pageobjects...` |
| `FileNotFoundError: ...features/...` | Feature file path wrong in scenarios() | Use `scenarios('../features/<file>.feature')` |
| `AttributeError: 'NewAccountModalPage' object has no attribute 'select_radio_person_account_radio'` | Method name wrong | Verify POM: it's `select_radio_rb_person_account_radio` |
| `TypeError: ConfigReader() takes no arguments` | Wrong conftest.py | Copy from salesforce_health_crm or booksdemo |
| `ERROR: file or directory not found: tests/...` | Wrong current directory | Use `Set-Location <PROJECT_PATH>` before pytest |

### Validation & Execution Checkpoints
| After | Action | Required |
|-------|--------|----------|
| Project creation | Auto-validated by scaffold | ✅ |
| Each Page JSON | `validate_file(page_json_path)` | ✅ |
| Feature file | `validate_file(feature_path)` | ✅ |
| Step definitions | `validate_project(project_path)` | ✅ |
| **All artifacts** | **Run pytest tests** | ✅ MANDATORY |

### Validation Error Handling (CRITICAL)
If `validate_project()` or `validate_file()` returns errors, **fix before running tests**.

Common errors: `page_json`, `page_json_schema`, `python_syntax`, `method_ref`, `hardcoded_locator`, `directory`, `feature_syntax`

**Validation Fix Loop:**
```
Validate → Errors Found → Fix Source File → Regenerate POM (if JSON changed) → Re-validate → Repeat until PASSED
```

→ **See:** `.github/instructions/core/06-test-debugging.instructions.md` for complete error type descriptions and fix actions

### Test Failure Handling
If tests fail, the agent MUST:
1. Analyze pytest output for specific failures
2. Fix identified issues (locators, page JSONs, step logic)
3. Regenerate POM if page JSON was modified
4. Re-run tests
5. Repeat until tests pass or document blocking issues
