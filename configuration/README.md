# UAF_SIMPLIFIED Configuration Directory

This directory contains the complete project template for automation testing projects.

## Structure

```
configuration/
└── project_template/          ← Complete ready-to-use project template
    ├── AGENT_INSTRUCTIONS.txt ← Quick reference for agents
    ├── README.md              ← Template documentation
    ├── configuration/         ← All config files (pre-configured)
    ├── features/              ← Empty (for feature files)
    ├── pageobjects/           ← Empty (for Page Objects)
    ├── pagejsons_playwright/  ← Empty (for Page JSONs)
    ├── tests/                 ← Test structure with conftest.py
    ├── reports/               ← Empty (for test reports)
    └── pytest.ini             ← Pytest configuration
```

## Usage

### For Agents - Quick Setup

**ONE COMMAND to create new project:**

```python
import shutil
shutil.copytree("configuration/project_template", "src/projects/YOUR_PROJECT_NAME")
```

That's it! All configuration files are ready to use.

### For Developers - Manual Setup

```bash
# Copy template
cp -r configuration/project_template src/projects/my_new_project

# Customize credentials (optional)
# Edit: src/projects/my_new_project/configuration/common/config.ini

# Start working
cd src/projects/my_new_project
pytest tests/
```

## What's Included

The project template includes:

✅ **Complete configuration** (logger.ini, pytest.ini, config.ini, qa.ini)
✅ **Test fixtures** (conftest.py with Playwright setup)
✅ **Directory structure** (all required folders)
✅ **Documentation** (README.md with instructions)
✅ **Quick reference** (AGENT_INSTRUCTIONS.txt)

## Benefits

- ⚡ **Fast**: One command to set up complete project
- 🎯 **Simple**: Just copy and optionally customize credentials
- ✅ **Reliable**: Pre-tested, working configuration
- 🔄 **Consistent**: All projects use same structure
- 🛡️ **Safe**: No risk of empty or malformed config files

## Files to Customize (Optional)

Only customize if needed:

| File | What to Change | When to Change |
|------|---------------|----------------|
| `configuration/common/config.ini` | Credentials, URLs | If using different application |
| `configuration/environments/qa.ini` | Environment settings | If environment-specific settings needed |
| **All other files** | **Don't touch** | **Never** |

## Quick Reference Documents

- `QUICK_PROJECT_SETUP.md` - Step-by-step guide (repository root)
- `project_template/README.md` - Template documentation
- `project_template/AGENT_INSTRUCTIONS.txt` - Quick agent reference
- `.cursor/agents/unified-automation.agent.md` - Full agent instructions

## Examples

### Python
```python
import shutil
from pathlib import Path

def create_project(name: str):
    """Create new project from template"""
    source = Path("configuration/project_template")
    dest = Path(f"src/projects/{name}")
    shutil.copytree(source, dest)
    return dest

# Usage
project = create_project("automation_test_17")
print(f"✅ Created: {project}")
```

### PowerShell
```powershell
$Name = "automation_test_17"
Copy-Item -Path "configuration\project_template" -Destination "src\projects\$Name" -Recurse
Write-Host "✅ Created: src\projects\$Name"
```

### Bash
```bash
NAME="automation_test_17"
cp -r configuration/project_template src/projects/$NAME
echo "✅ Created: src/projects/$NAME"
```

## Verification

After copying, verify the project structure:

```python
from pathlib import Path

def verify_project(name: str):
    """Verify project is complete"""
    project = Path(f"src/projects/{name}")
    
    required = [
        "pytest.ini",
        "configuration/common/config.ini",
        "configuration/common/logger.ini",
        "tests/conftest.py",
    ]
    
    for file in required:
        path = project / file
        assert path.exists(), f"Missing: {file}"
        assert path.stat().st_size > 0, f"Empty: {file}"
    
    print(f"✅ Project '{name}' is complete and valid")

# Usage
verify_project("automation_test_17")
```

## Migration from Old Approach

**Old way** (deprecated - multiple individual file copies):
```bash
# DON'T DO THIS
cp configuration/templates/logger.ini.template src/projects/my_project/...
cp configuration/templates/pytest.ini.template src/projects/my_project/...
# ... many more commands
```

**New way** (current - single folder copy):
```bash
# DO THIS INSTEAD
cp -r configuration/project_template src/projects/my_project
```

## Troubleshooting

### Template Not Found
```python
from pathlib import Path
template = Path("configuration/project_template")
assert template.exists(), "Template folder missing!"
```

### Copy Failed
```python
import shutil
from pathlib import Path

# Remove incomplete copy
project = Path(f"src/projects/{name}")
if project.exists():
    shutil.rmtree(project)

# Copy again
shutil.copytree("configuration/project_template", project)
```

### Files Are Empty
```python
# Verify template is intact
config = Path("configuration/project_template/pytest.ini")
assert config.stat().st_size > 0, "Template is corrupted!"
```

## Support

For questions or issues:

1. Read `project_template/README.md` for template details
2. Read `QUICK_PROJECT_SETUP.md` for setup guide
3. Check `.cursor/agents/unified-automation.agent.md` for agent instructions
4. Verify template integrity with verification script above
