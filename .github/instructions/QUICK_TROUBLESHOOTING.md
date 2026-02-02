# Quick Troubleshooting Guide

## Test Execution Failures - Root Causes

### 1. Wrong POM Method Names (Most Common!)

**Error:**
```
AttributeError: 'NewAccountModalPage' object has no attribute 'select_radio_person_account_radio'
```

**Root Cause:** Assumed method name instead of reading generated POM.

**Fix:**
```python
# ALWAYS read generated POM first:
from pathlib import Path
pom = Path("src/projects/my_project/pageobjects/pw_pages/NewAccountModalPage.py")
print(pom.read_text())  # Shows actual method names

# Correct method name from POM:
modal_page.select_radio_rb_person_account_radio()  # Note the 'rb_' prefix!
```

**Element Type → Method Prefix Mapping:**
- RadioButton → `select_radio_rb_*`
- ComboBox → `click_cmb_*`
- TextBox → `input_text_tb_*`, `get_value_tb_*`
- Button → `click_btn_*`
- Link → `click_link_*`
- Tab → `click_tab_*`
- Label → `is_present_lb_*`

---

### 2. Wrong Import Paths

**Error:**
```
ModuleNotFoundError: No module named 'pageobjects'
```

**Root Cause:** Missing `projects.<project_name>` prefix in imports.

**Fix:**
```python
# ❌ WRONG
from pageobjects.pw_pages.LoginPage import LoginPage

# ✅ CORRECT
from projects.salesforce_health_crm10.pageobjects.pw_pages.LoginPage import LoginPage
```

---

### 3. Wrong Feature File Path

**Error:**
```
FileNotFoundError: ...tests/features/patient_care_plan_management.feature
```

**Root Cause:** Feature file in wrong location or wrong path in scenarios().

**Fix:**
- Feature files go in `features/` NOT `tests/features/`
- Path in step definitions: `scenarios('../features/<file>.feature')`

```python
# ✅ CORRECT structure:
# src/projects/my_project/
#   ├── features/
#   │   └── patient_management.feature  ← HERE
#   └── tests/
#       └── step_defs/
#           └── test_patient_steps.py

# In test_patient_steps.py:
scenarios('../features/patient_management.feature')
```

---

### 4. Wrong ConfigReader Usage

**Error:**
```
TypeError: ConfigReader() takes no arguments
AttributeError: type object 'ConfigReader' has no attribute 'get'
```

**Root Cause:** Generated conftest.py has wrong ConfigReader usage.

**Fix:** Copy from working project:
```python
import shutil
from pathlib import Path

# For Salesforce:
shutil.copy(
    "src/projects/salesforce_health_crm/tests/conftest.py",
    "src/projects/my_project/tests/conftest.py"
)

# For Web:
shutil.copy(
    "src/projects/booksdemo/tests/conftest.py",
    "src/projects/my_project/tests/conftest.py"
)
```

**Correct ConfigReader usage in conftest.py:**
```python
@pytest.fixture(scope='session')
def prop():
    ConfigReader.load_all_configs()
    return ConfigReader

# Access config:
browser_type = prop.environment.get('browser', 'browser', fallback='chromium')
```

---

### 5. Running Pytest from Wrong Directory

**Error:**
```
ERROR: file or directory not found: tests/step_defs/test_patient_steps.py
```

**Root Cause:** Running pytest from workspace root instead of project directory.

**Fix:**
```powershell
# ❌ WRONG (from workspace root)
cd c:\Users\...\hcsc_simplified
pytest tests/step_defs/...  # Looks in wrong place!

# ✅ CORRECT (from project directory)
Set-Location "c:\Users\...\hcsc_simplified\src\projects\my_project"
$env:PYTHONPATH = "c:\Users\...\hcsc_simplified\src"
pytest tests/step_defs/test_patient_steps.py -v
```

---

### 6. Hardcoded Locators in Step Definitions

**Error:**
```
[ERROR] hardcoded_locator: Line 145: Hardcoded locator detected (get_by_role() direct call)
```

**Root Cause:** Using page.get_by_role() instead of POM methods.

**Fix:**
```python
# ❌ WRONG
page.get_by_role('button', name='Save').click()
page.locator('#username').fill('value')

# ✅ CORRECT
patient_form.click_btn_save_button()
login_page.input_text_tb_username('value')
```

**Rule:** ALL locators must be in Page JSON → accessed via POM methods.

---

## Pre-Flight Checklist (Run Before Every Test Execution)

```bash
# 1. Verify conftest.py source
cat src/projects/my_project/tests/conftest.py | grep "ConfigReader"
# Should see: ConfigReader.load_all_configs()

# 2. Verify feature file location
ls src/projects/my_project/features/*.feature
# Should show features, NOT tests/features

# 3. Read POM to get method names
cat src/projects/my_project/pageobjects/pw_pages/NewAccountModalPage.py | grep "def "
# Shows actual method names like select_radio_rb_*

# 4. Verify step definition imports
head -20 src/projects/my_project/tests/step_defs/test_steps.py
# Should see: from projects.my_project.pageobjects...

# 5. Run from correct directory
pwd
# Should be: .../src/projects/my_project (NOT workspace root)

# 6. Then run tests
$env:PYTHONPATH = "..\..\.."; pytest tests/step_defs/test_steps.py -v
```

---

## Quick Debugging Commands

### Check POM Method Names
```powershell
Select-String -Path "src/projects/*/pageobjects/pw_pages/*.py" -Pattern "def " | Select-Object -First 20
```

### Validate Project
```powershell
$env:PYTHONPATH = "src"
python -c "from collab.ui.utils.project_scaffold import validate_project; validate_project('src/projects/my_project')"
```

### Check Feature File Path
```powershell
Get-ChildItem -Recurse -Filter *.feature
# Should be in features/ not tests/features/
```

### Verify Import Paths
```powershell
Select-String -Path "src/projects/*/tests/step_defs/*.py" -Pattern "^from " | Select-Object -First 10
# Should see: from projects.<name>.pageobjects...
```
