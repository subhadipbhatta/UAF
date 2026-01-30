# Project Setup

## Using Project Scaffold

### Recommended: Get or Create Project
**ALWAYS use `get_or_create_project()`** - handles existing projects safely:

```python
from collab.ui.utils.project_scaffold import ProjectScaffold

scaffold = ProjectScaffold()

# Safe: Returns existing project or creates new one
project_path, info = scaffold.get_or_create_project(
    project_name="my_project",
    base_url="https://example.com",
    environment="qa"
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
# Check if project exists
python -m collab.ui.utils.project_scaffold.scaffold_manager info my_project

# Get or create (recommended)
python -m collab.ui.utils.project_scaffold.scaffold_manager get-or-create my_project https://example.com

# Create new (fails if exists)
python -m collab.ui.utils.project_scaffold.scaffold_manager create my_project https://example.com

# Force create (overwrites config files only)
python -m collab.ui.utils.project_scaffold.scaffold_manager create my_project https://example.com --force
```

### Options
| Option | Default | Description |
|--------|---------|-------------|
| project_name | Required | Project directory name |
| base_url | Required | Application URL |
| environment | qa | Environment config name |
| browser_type | chromium | Browser (chromium, firefox, webkit) |
| headless | false | Headless mode |
| slow_mo | 500 | Slow motion delay (ms) |
| timeout | 30000 | Default timeout (ms) |
| force | false | Overwrite existing config files |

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

## Adding Environments

Add additional environments to existing projects:

```python
scaffold.add_environment(
    project_dir="src/projects/my_project",
    environment="staging",
    base_url="https://staging.example.com"
)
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
