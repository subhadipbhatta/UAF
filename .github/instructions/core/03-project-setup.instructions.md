---
applyTo: src/projects/**, configuration/**
---

# Project Setup

## Configuration Templates (Preferred Method)

### ⚠️ ALWAYS USE TEMPLATES FIRST

**CRITICAL**: Use pre-tested configuration templates from `configuration/templates/` instead of generating files from scratch.

### Template Files Available

| Template | Copy To | Purpose |
|----------|---------|---------|
| `logger.ini.template` | `src/projects/<project>/configuration/common/logger.ini` | Logging configuration |
| `pytest.ini.template` | `src/projects/<project>/pytest.ini` | Pytest runner config |
| `config.ini.template` | `src/projects/<project>/configuration/common/config.ini` | Common settings |
| `qa.ini.template` | `src/projects/<project>/configuration/environments/qa.ini` | QA environment |
| `conftest.py.template` | `src/projects/<project>/tests/conftest.py` | Pytest fixtures |

### Quick Setup Steps

1. **Create project directories**:
```bash
mkdir -p src/projects/<project_name>/configuration/common
mkdir -p src/projects/<project_name>/configuration/environments
mkdir -p src/projects/<project_name>/tests
```

2. **Copy template files**:
```bash
# From configuration/templates/ to project directories
cp configuration/templates/logger.ini.template src/projects/<project>/configuration/common/logger.ini
cp configuration/templates/pytest.ini.template src/projects/<project>/pytest.ini
cp configuration/templates/config.ini.template src/projects/<project>/configuration/common/config.ini
cp configuration/templates/qa.ini.template src/projects/<project>/configuration/environments/qa.ini
cp configuration/templates/conftest.py.template src/projects/<project>/tests/conftest.py
```

3. **Customize project-specific values**:
   - Update credentials in `config.ini`
   - Modify Salesforce org details in `qa.ini`
   - Adjust timeouts if needed

4. **Verify files are not empty**:
```python
# Always verify after copying
assert Path("src/projects/<project>/configuration/common/logger.ini").stat().st_size > 0
```

### Benefits of Using Templates

- ✅ **Pre-tested**: Templates are verified working configurations
- ✅ **Consistent**: All projects use same structure
- ✅ **Faster**: No need to generate from scratch
- ✅ **Reliable**: Reduces configuration errors
- ✅ **Maintainable**: Single source of truth

### Template Documentation

See `configuration/templates/README.md` for:
- Detailed template descriptions
- Modification guidelines
- Troubleshooting tips
- Best practices

## Using Project Scaffold

### ⚠️ CRITICAL: Project Location Rules
**Projects MUST be created in `src/projects/` folder ONLY**

✅ **CORRECT - Do NOT pass output_dir:**
```python
scaffold.get_or_create_project(
    project_name="my_project",
    base_url="https://example.com",
    environment="qa"  # Named parameter for environment config
)
# → Creates: src/projects/my_project/
```

❌ **WRONG - Passing 'qa' as positional arg (output_dir):**
```python
scaffold.get_or_create_project("my_project", "https://example.com", "qa")
# → Creates: qa/my_project/ (WRONG LOCATION!)
```

### Recommended: Get or Create Project
**ALWAYS use `get_or_create_project()`** - handles existing projects safely:

```python
from collab.ui.utils.project_scaffold import ProjectScaffold

scaffold = ProjectScaffold()

# Safe: Returns existing project or creates new one in src/projects/
project_path, info = scaffold.get_or_create_project(
    project_name="my_project",
    base_url="https://example.com",
    environment="qa"  # This is environment config, NOT folder location
)

# Check what happened
if info.exists and info.page_json_count > 0:
    print(f"Using existing project with {info.page_json_count} page JSONs")
else:
    print("Created new project")
```

### Check Project Status
```python
# Check if project exists without creating
info = scaffold.get_project_info("my_project")

print(f"Exists: {info.exists}")
print(f"Status: {info.status.value}")  # NOT_EXISTS, EXISTS_VALID, EXISTS_PARTIAL, EXISTS_INVALID
print(f"Page JSONs: {info.page_json_count}")
print(f"Features: {info.feature_count}")
print(f"Step Definitions: {info.step_def_count}")
```

### Project Status Values
| Status | Meaning | Action |
|--------|---------|--------|
| `NOT_EXISTS` | Project not found | Create new |
| `EXISTS_VALID` | Exists, passes validation | Use existing |
| `EXISTS_PARTIAL` | Exists, has some artifacts | Continue adding |
| `EXISTS_INVALID` | Exists, has validation errors | Fix errors first |

### CLI Usage
```bash
# Check if project exists (creates in src/projects/ by default)
python -m collab.ui.utils.project_scaffold.scaffold_manager info my_project

# Get or create (recommended) - creates in src/projects/ folder
python -m collab.ui.utils.project_scaffold.scaffold_manager get-or-create my_project https://example.com

# Create new (fails if exists) - creates in src/projects/ folder
python -m collab.ui.utils.project_scaffold.scaffold_manager create my_project https://example.com

# Force create (overwrites config files only)
python -m collab.ui.utils.project_scaffold.scaffold_manager create my_project https://example.com --force

# Add new URL/app to existing project
python -m collab.ui.utils.project_scaffold.scaffold_manager add-environment src/projects/my_project app2 https://different-url.com
```

### Options
| Option | Default | Description |
|--------|---------|-------------|
| project_name | Required | Project directory name |
| base_url | Required | Application URL |
| output_dir | None (src/projects/) | ⚠️ Do NOT set - leave as None for src/projects/ |
| environment | qa | Environment config name (NOT folder location!) |
| browser_type | chromium | Browser (chromium, firefox, webkit) |
| headless | false | Headless mode |
| slow_mo | 500 | Slow motion delay (ms) |
| timeout | 30000 | Default timeout (ms) |
| user_data_dir | (empty) | Persistent browser profile path (for Salesforce MFA) |
| force | false | Overwrite existing config files |

### Salesforce Projects: Persistent Browser Profile (MFA Bypass)

For Salesforce projects requiring MFA, use `user_data_dir` to persist browser session:

**Python API:**
```python
scaffold.create_project(
    project_name="salesforce_health_crm",
    base_url="https://login.salesforce.com",
    user_data_dir="./browser_profile"  # Relative to project
)
```

**CLI:**
```bash
python -m collab.ui.utils.project_scaffold.scaffold_manager create salesforce_crm https://login.salesforce.com --user-data-dir ./browser_profile
```

**How it works:**
1. First test run: Login manually, complete MFA
2. Browser session saved to `user_data_dir`
3. Subsequent runs: Session reused, MFA skipped

**Configuration (qa.ini):**
```ini
[browser]
browser = chromium
user_data_dir = ./browser_profile
```

## Generated Directory Structure
```
src/projects/<project_name>/
├── __init__.py
├── conftest.py                    # Framework path setup
├── pytest.ini                     # Pytest configuration
├── configuration/
│   ├── common/
│   │   ├── config.ini             # App settings
│   │   └── logger.ini             # Logging config
│   └── environments/
│       └── qa.ini                 # Environment-specific settings
├── features/                      # BDD feature files
├── pagejsons_playwright/          # Page JSON definitions
├── pageobjects/
│   ├── __init__.py
│   └── pw_pages/                  # Generated page objects
│       └── __init__.py
├── reports/logs/utility/          # Test logs
└── tests/
    ├── __init__.py
    ├── conftest.py                # Test fixtures
    └── step_defs/                 # BDD step definitions
        └── __init__.py
```

## Adding Different URLs/Apps to Existing Project

### Scenario 1: Same App, Different Environment (staging, prod, etc.)
Add environment-specific configuration with different URL:

**Python API:**
```python
scaffold.add_environment(
    project_dir="src/projects/my_project",
    environment="staging",
    base_url="https://staging.example.com"
)
```

**CLI:**
```bash
python -m collab.ui.utils.project_scaffold.scaffold_manager add-environment src/projects/my_project staging https://staging.example.com
```

This creates: `configuration/environments/staging.ini`

**Usage:** Run tests with different environment:
```powershell
$env:PYTHONPATH = "<FRAMEWORK_SRC_PATH>"; pytest tests/ -v --env=staging
```

### Scenario 2: Different App/Module in Same Project
When user provides a **different URL for a new app/module** within the same project:

1. **Add new environment config** for the new app URL:

**Python API:**
```python
scaffold.add_environment(
    project_dir="src/projects/my_project",
    environment="app2",  # or descriptive name like "admin_portal"
    base_url="https://different-app.example.com"
)
```

**CLI:**
```bash
python -m collab.ui.utils.project_scaffold.scaffold_manager add-environment src/projects/my_project app2 https://different-app.example.com
```

2. **Create page JSONs** with app-specific prefix:
```
pagejsons_playwright/
├── app1_login_page.json      # Original app pages
├── app1_dashboard_page.json
├── app2_login_page.json      # New app pages (prefixed)
├── app2_settings_page.json
```

3. **Create separate feature files** per app:
```
features/
├── app1_user_login.feature
├── app2_admin_settings.feature
```

4. **Update tests/conftest.py** to support multiple base URLs:
```python
@pytest.fixture
def app2_base_url(prop):
    """Base URL for app2 from app2.ini environment"""
    return prop.environment.get("urls", "test.baseURI1.homepage")
```

### Scenario 3: Quick URL Addition (Manual Config Update)
For simple cases, manually add URL to existing environment config:

**Edit:** `configuration/environments/qa.ini`
```ini
[urls]
test.baseURI1.homepage = https://original-app.example.com
test.baseURI2.homepage = https://different-app.example.com
test.baseURI3.admin = https://admin.example.com
```

**Access in tests:**
```python
@pytest.fixture
def app2_url(prop):
    return prop.environment.get("urls", "test.baseURI2.homepage")

@pytest.fixture  
def admin_url(prop):
    return prop.environment.get("urls", "test.baseURI3.admin")
```

### Best Practices for Multi-App Projects

| Approach | When to Use |
|----------|-------------|
| New Environment | Same app, different deployment (qa, staging, prod) |
| URL in Config | Multiple apps sharing test infrastructure |
| Prefixed Page JSONs | Clear separation of page objects per app |
| Separate Features | Independent test scenarios per app |

### Naming Convention for Multi-App
```
# Page JSONs
<app_prefix>_<page_name>_page.json

# Features  
<app_prefix>_<feature_name>.feature

# Step Definitions
test_<app_prefix>_<feature>_steps.py
```

## Key Fixtures (auto-generated in tests/conftest.py)

| Fixture | Scope | Description |
|---------|-------|-------------|
| `playwright_manager` | session | Playwright instance manager |
| `playwright_browser_context` | function | Browser, context, page per test |
| `page` | function | Playwright Page object |
| `browser` | function | Browser instance |
| `context` | function | Browser context |
| `base_url` | function | Base URL from config |
| `prop` | session | Configuration reader |
| `logger` | session | Logger instance |

## Artifact Validation

Projects are automatically validated after creation. Validation checks:

| Check | Description |
|-------|-------------|
| Directory Structure | All required directories exist |
| Required Files | conftest.py, pytest.ini, configs present |
| Python Syntax | All .py files have valid syntax |
| INI Syntax | All .ini files are parseable |
| Page JSON Schema | Validates pageName, locators, elementType |
| Feature Files | Has Feature: and Scenario: declarations |
| Template Variables | No unsubstituted ${VARIABLE} placeholders |

### Validation API

```python
from collab.ui.utils.project_scaffold import ProjectScaffold, validate_project

# Validate during creation (default)
scaffold = ProjectScaffold()
project_path, result = scaffold.create_project("my_project", "https://example.com")
if not result.is_valid:
    for error in result.errors:
        print(error)

# Validate existing project
result = validate_project("src/projects/my_project")
print(result.summary())  # "Validation PASSED: 0 errors, 2 warnings"

# Skip validation during creation
project_path, _ = scaffold.create_project("my_project", "https://example.com", validate=False)
```

### CLI Validation

```bash
# Create with validation (default)
python -m collab.ui.utils.project_scaffold.scaffold_manager create my_project https://example.com

# Create without validation
python -m collab.ui.utils.project_scaffold.scaffold_manager create my_project https://example.com --no-validate

# Validate existing project
python -m collab.ui.utils.project_scaffold.scaffold_manager validate src/projects/my_project
```

### Validation Result Structure

```python
result.is_valid      # True if no errors
result.errors        # List of error-level issues
result.warnings      # List of warning-level issues
result.summary()     # "Validation PASSED: 0 errors, 1 warnings"
```

## Template Location

Templates are stored in:
```
src/collab/ui/utils/project_scaffold/templates/
├── root_conftest.py.tpl
├── tests_conftest.py.tpl
├── pytest.ini.tpl
├── config.ini.tpl
├── environment.ini.tpl
├── logger.ini.tpl
└── init.py.tpl
```

Custom templates can be provided via `ProjectScaffold(templates_dir="/path/to/templates")`.

## Test Execution

### PowerShell (Windows)
```powershell
$env:PYTHONPATH = "<FRAMEWORK_SRC_PATH>"; pytest <PROJECT_PATH>/tests/step_defs/<test_file>.py -v --tb=short
```

### Example
```powershell
$env:PYTHONPATH = "c:\Users\PawanKumarSingh\demo\hcsc_simplified\src"; pytest tests/step_defs/test_appointment_management_steps.py -v --tb=short
```

### Run All Tests
```powershell
$env:PYTHONPATH = "<FRAMEWORK_SRC_PATH>"; pytest <PROJECT_PATH>/tests/ -v --tb=short
```

### Bash (Linux/Mac)
```bash
PYTHONPATH=<FRAMEWORK_SRC_PATH> pytest <PROJECT_PATH>/tests/step_defs/<test_file>.py -v --tb=short
```

### Variables
| Variable | Description |
|----------|-------------|
| `<FRAMEWORK_SRC_PATH>` | Path to framework src folder (e.g., `c:\Users\...\hcsc_simplified\src`) |
| `<PROJECT_PATH>` | Path to project folder (e.g., `src/projects/my_project`) |
| `<test_file>.py` | Test step definition file (e.g., `test_login_steps.py`) |
