# Playwright BDD Test Automation Instructions

## 🚨 MANDATORY: MCP BROWSING REQUIRED (CRITICAL RULE)

**YOU MUST BROWSE THE LIVE APPLICATION USING MCP-SERVER BEFORE CREATING ANY PAGE JSON FILES.**

### ❌ ABSOLUTELY FORBIDDEN:
- Creating Page JSONs manually or from assumptions
- Copying Page JSONs from other projects
- Reusing locators from existing projects
- Guessing element types or locator values
- Using generic/template Page JSONs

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

```python
from collab.ui.utils.project_scaffold import ProjectScaffold

scaffold = ProjectScaffold()

# RECOMMENDED: Handles existing projects safely
project_path, info = scaffold.get_or_create_project(
    project_name="my_project",
    base_url="https://example.com",
    environment="qa"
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
│   └── 06-test-debugging.md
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

## Quick Reference

### Core (Always)
- MCP setup and verification
- Workflow pipeline for 30+ steps
- Project structure
- Page JSON format
- BDD generation
- Test debugging

### Web Module
- Generic locator strategies (data-testid, id, role)
- Standard wait patterns
- Common web patterns

### Salesforce Module
- Sibling/child first locator approach
- NO networkidle (element-based waits only)
- Lightning-specific patterns
- Dynamic component handling

## Agent Behavior

### Code-Only Approach
- Generate code artifacts only
- NO documentation files
- NO README generation
- NO markdown explanations in files
- Focus on: Page JSON, Feature files, Step definitions, POM

### Large Scenario Support (30+ Steps)
- Execute in phases
- Save page JSONs progressively
- Track completion status
- Resume capability

### Artifact Generation Order
1. **MANDATORY FIRST STEP: Browse Live App with MCP-server** - Capture DOM, identify locators
2. **Create Project**: Use `ProjectScaffold.create_project()` - validates automatically
3. **Page JSONs**: Generate ONLY from MCP browsing data, then `validate_file()` each
4. **Feature file**: Complete BDD scenarios
5. **POM generation**: Run `auto_pom_generator_playwright.py write`
6. **Step definitions**: Import page objects, **verify method names from generated POM**
7. **Final Validation**: Run `validate_project()` before test execution
8. **Run Tests (MANDATORY)**: Execute pytest and verify results

**⚠️ CRITICAL: Steps 1-3 are interdependent. You CANNOT create valid Page JSONs without MCP browsing first!**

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

### Test Execution (MANDATORY)
**ALWAYS run tests after generating all artifacts** - never skip this step:

```python
# After generating artifacts, ALWAYS execute tests
# PowerShell (Windows):
$env:PYTHONPATH = "<FRAMEWORK_SRC_PATH>"; pytest <PROJECT_PATH>/tests/step_defs/<test_file>.py -v --tb=short

# If tests fail:
# 1. Analyze error output
# 2. Fix page JSONs, locators, or step definitions
# 3. Regenerate POM if page JSON changed
# 4. Re-run tests until passing or identify blocking issues
```

### Test Execution Command

**PowerShell (Windows):**
```powershell
$env:PYTHONPATH = "<FRAMEWORK_SRC_PATH>"; pytest <PROJECT_PATH>/tests/step_defs/<test_file>.py -v --tb=short
```

**Example:**
```powershell
$env:PYTHONPATH = "c:\Users\PawanKumarSingh\demo\hcsc_simplified\src"; pytest tests/step_defs/test_appointment_management_steps.py -v --tb=short
```

### Validation & Execution Checkpoints
| After | Action | Required |
|-------|--------|----------|
| Project creation | Auto-validated by scaffold | ✅ |
| Each Page JSON | `validate_file(page_json_path)` | ✅ |
| Feature file | `validate_file(feature_path)` | ✅ |
| Step definitions | `validate_project(project_path)` | ✅ |
| **All artifacts** | **Run pytest tests** | ✅ MANDATORY |

### Validation Error Handling (CRITICAL)
If `validate_project()` or `validate_file()` returns errors, **fix before running tests**:

| Error Type | Fix Action |
|------------|------------|
| `page_json` | Fix invalid elementType/method in Page JSON |
| `page_json_schema` | Add missing required keys (pageName, locators, etc.) |
| `python_syntax` | Regenerate POM or fix generated code |
| `method_ref` | Fix Page JSON element name OR fix step definition method call |
| `hardcoded_locator` | **REMOVE locator from step def, add to Page JSON, use PO method** |
| `directory` | Run scaffold to create missing folders |
| `feature_syntax` | Fix Gherkin syntax (Given/When/Then keywords) |

### No Hardcoded Locators (ENFORCED)
The validator will **REJECT** step definitions containing ANY locators:
```python
# ❌ FORBIDDEN - causes hardcoded_locator error
page.locator("#btn").click()
page.get_by_role("button").click()

# ✅ CORRECT - use Page Object methods
login_page.click_btn_submit()
```

**Validation Fix Loop:**
```
Validate → Errors Found → Fix Source File → Regenerate POM (if JSON changed) → Re-validate → Repeat until PASSED
```

**Common method_ref Error Fix:**
```python
# Error: Method 'click_btn_save' not found, Available: click_btn_save_button
# Fix: Update step definition to use the actual generated method name
page.click_btn_save_button()  # ← Use actual method from Page Object
```

→ **See:** `06-test-debugging.md` for detailed validation error fixes

### Test Failure Handling
If tests fail, the agent MUST:
1. Analyze pytest output for specific failures
2. Fix identified issues (locators, page JSONs, step logic)
3. Regenerate POM if page JSON was modified
4. Re-run tests
5. Repeat until tests pass or document blocking issues
