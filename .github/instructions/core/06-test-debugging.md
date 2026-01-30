# Test Debugging

## Pre-Debug: Validate First
Before debugging test failures, run validation to catch common issues:
```python
from collab.ui.utils.project_scaffold import validate_project

result = validate_project("src/projects/my_project")
if not result.is_valid:
    print("Fix these errors first:")
    for error in result.errors:
        print(f"  - {error}")
```

## Error → Fix Mapping
| Error | Fix |
|-------|-----|
| strict mode violation | Add `"locatorChain": "first"` |
| Timeout/not found | Add `waitAction` with timeout |
| networkidle timeout | Replace with element `waitAction` |
| Dynamic parameter issues | Verify `isDynamic` and `dynamicParameter` |
| Unsubstituted ${VAR} | Re-run scaffold or fix template vars |
| Missing page JSON keys | Add required keys (pageName, locators, etc.) |
| Python syntax error | Check generated files for errors |

## Fix: Strict Mode Violation
```json
{
  "elementName": "button",
  "locatorChain": "first"
}
```

## Fix: Element Not Found
```json
{
  "elementName": "element",
  "waitAction": {
    "type": "wait_for_visible",
    "timeout": 30000,
    "state": "visible"
  }
}
```

## Fix: Dynamic Locator
```json
{
  "elementName": "dynamic_link",
  "locatorIdentifierValue": "link[name='${param}']",
  "isDynamic": true,
  "dynamicParameter": "param",
  "locatorChain": "first",
  "waitAction": {"type": "wait_for_visible", "timeout": 30000}
}
```

## Timeout Guidelines
| Element Type | Timeout |
|--------------|---------|
| Static | 10000ms |
| AJAX-loaded | 30000ms |
| Heavy data | 45000-60000ms |
| Loading spinners | 15000-20000ms |

## After Fix

### 1. Validate the fix
```python
from collab.ui.utils.project_scaffold import validate_file

# Validate the fixed file
result = validate_file("path/to/fixed_page.json")
assert result.is_valid, result.errors
```

### 2. Regenerate POM
```bash
cd <PROJECT_PATH>
python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
```

### 3. Final validation
```python
from collab.ui.utils.project_scaffold import validate_project

result = validate_project("src/projects/my_project")
assert result.is_valid, f"Validation failed: {result.errors}"
```

### 4. Run tests

**PowerShell (Windows):**
```powershell
$env:PYTHONPATH = "<FRAMEWORK_SRC_PATH>"; pytest <PROJECT_PATH>/tests/step_defs/<test_file>.py -v --tb=short
```

**Example:**
```powershell
$env:PYTHONPATH = "c:\Users\PawanKumarSingh\demo\hcsc_simplified\src"; pytest tests/step_defs/test_appointment_management_steps.py -v --tb=short
```

## Validation CLI
```bash
# Validate entire project
python -m collab.ui.utils.project_scaffold.scaffold_manager validate src/projects/my_project

# Exit code 0 = valid, 1 = errors found
```
