# Quick Project Setup Guide

## For Agents: Super Simple 3-Step Setup

### Step 1: Copy Template Folder
```python
import shutil

# Copy entire template to new project
project_name = "my_salesforce_project"
shutil.copytree(
    "configuration/project_template",
    f"src/projects/{project_name}"
)
```

Or using shell:
```bash
cp -r configuration/project_template src/projects/my_salesforce_project
```

### Step 2: Customize Config (Only 2 Values!)
Edit `src/projects/my_salesforce_project/configuration/common/config.ini`:
```ini
[credentials]
username=amit_mittal-qpmg@force.com  # ← Change if needed
password=epam@1234                    # ← Change if needed
```

### Step 3: Start Automation
Now you can:
- Browse Salesforce and create Page JSONs
- Generate Page Objects
- Create feature files
- Generate step definitions
- Run tests

## That's It! 🎉

Everything else is pre-configured:
✅ Logging (logger.ini)
✅ Pytest (pytest.ini)
✅ Fixtures (conftest.py)
✅ Browser settings (config.ini)
✅ Directory structure (all folders created)

## What's Included in Template

```
configuration/project_template/     ← Copy this entire folder
├── configuration/
│   ├── common/
│   │   ├── config.ini             ← Pre-configured (just update credentials)
│   │   └── logger.ini             ← Pre-configured (don't touch)
│   └── environments/
│       └── qa.ini                 ← Pre-configured (optional edits)
├── features/                      ← Empty (you'll generate files here)
├── pageobjects/pw_pages/          ← Empty (you'll generate files here)
├── pagejsons_playwright/          ← Empty (you'll generate files here)
├── tests/
│   ├── conftest.py                ← Pre-configured (don't touch)
│   └── step_defs/                 ← Empty (you'll generate files here)
├── reports/                       ← Empty (auto-populated)
├── pytest.ini                     ← Pre-configured (don't touch)
└── README.md                      ← Template documentation
```

## Examples

### Python Copy
```python
import shutil
from pathlib import Path

def create_project(project_name: str):
    """Create new project from template"""
    source = Path("configuration/project_template")
    destination = Path(f"src/projects/{project_name}")
    
    # Copy entire template
    shutil.copytree(source, destination)
    
    print(f"✅ Project created: {destination}")
    print(f"✅ Update credentials in: {destination}/configuration/common/config.ini")
    
    return destination

# Usage
project_path = create_project("salesforce_opportunity_mgmt_17")
```

### PowerShell Copy
```powershell
$ProjectName = "salesforce_opportunity_mgmt_17"
Copy-Item -Path "configuration\project_template" -Destination "src\projects\$ProjectName" -Recurse
Write-Host "✅ Project created: src\projects\$ProjectName"
```

### Bash Copy
```bash
PROJECT_NAME="salesforce_opportunity_mgmt_17"
cp -r configuration/project_template src/projects/$PROJECT_NAME
echo "✅ Project created: src/projects/$PROJECT_NAME"
```

## Verification

After copying, verify the structure:
```python
from pathlib import Path

def verify_project(project_name: str):
    """Verify project structure is complete"""
    project_path = Path(f"src/projects/{project_name}")
    
    required_files = [
        "configuration/common/config.ini",
        "configuration/common/logger.ini",
        "configuration/environments/qa.ini",
        "pytest.ini",
        "tests/conftest.py",
    ]
    
    for file_path in required_files:
        full_path = project_path / file_path
        assert full_path.exists(), f"Missing: {file_path}"
        assert full_path.stat().st_size > 0, f"Empty: {file_path}"
    
    print(f"✅ All configuration files present and valid")

# Usage
verify_project("salesforce_opportunity_mgmt_17")
```

## Common Customizations

### Update Salesforce Credentials
```ini
# config.ini
[credentials]
username=different_user@salesforce.com
password=different_password
```

### Update Salesforce Org Details
```ini
# qa.ini
[qa_salesforce]
org_id=00D123456789ABC
sandbox_type=developer
api_version=v60.0
```

### Add Project-Specific Fixtures
```python
# tests/conftest.py (add at bottom)

@pytest.fixture
def my_custom_fixture():
    """Project-specific fixture"""
    # Setup
    yield
    # Teardown
```

## Troubleshooting

### Copy Failed
```python
# If destination exists, remove it first
import shutil
from pathlib import Path

project_path = Path(f"src/projects/{project_name}")
if project_path.exists():
    shutil.rmtree(project_path)

# Then copy again
shutil.copytree("configuration/project_template", project_path)
```

### Files Are Empty
```python
# Verify template is intact
from pathlib import Path

template_config = Path("configuration/project_template/configuration/common/config.ini")
assert template_config.exists(), "Template is missing!"
assert template_config.stat().st_size > 0, "Template is corrupted!"
```

## Benefits of This Approach

✅ **Faster**: Copy entire folder in one command
✅ **Simpler**: No individual file copying
✅ **Safer**: Less chance of missing files
✅ **Complete**: All directories and files included
✅ **Tested**: Template is pre-tested and working

## Migration from Old Approach

If you have old template files (*.template), they are obsolete. Use `project_template/` folder instead.

Old way (deprecated):
```bash
# DON'T DO THIS ANYMORE
cp configuration/templates/logger.ini.template src/projects/my_project/...
cp configuration/templates/pytest.ini.template src/projects/my_project/...
# ... many more copies
```

New way (current):
```bash
# DO THIS INSTEAD
cp -r configuration/project_template src/projects/my_project
```

## For More Information

- Template contents: `configuration/project_template/README.md`
- Agent instructions: `.cursor/agents/salesforce-automation.agent.md`
- Detailed guide: `CONFIGURATION_TEMPLATES_GUIDE.md`
