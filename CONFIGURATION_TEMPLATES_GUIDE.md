# Configuration Templates Quick Reference

## Overview

Configuration templates are located in `configuration/templates/` and provide pre-tested, standardized configuration files for all Salesforce automation projects.

## Why Use Templates?

- ✅ **Faster** project setup (copy vs generate)
- ✅ **More reliable** (pre-tested configurations)
- ✅ **Consistent** across all projects
- ✅ **Less error-prone** (no generation bugs)
- ✅ **Easy to maintain** (single source of truth)

## Quick Start

### For New Projects

```bash
# 1. Create project structure
PROJECT_NAME="your_project_name"
mkdir -p src/projects/$PROJECT_NAME/configuration/common
mkdir -p src/projects/$PROJECT_NAME/configuration/environments
mkdir -p src/projects/$PROJECT_NAME/tests

# 2. Copy all templates
cp configuration/templates/logger.ini.template src/projects/$PROJECT_NAME/configuration/common/logger.ini
cp configuration/templates/pytest.ini.template src/projects/$PROJECT_NAME/pytest.ini
cp configuration/templates/config.ini.template src/projects/$PROJECT_NAME/configuration/common/config.ini
cp configuration/templates/qa.ini.template src/projects/$PROJECT_NAME/configuration/environments/qa.ini
cp configuration/templates/conftest.py.template src/projects/$PROJECT_NAME/tests/conftest.py

# 3. Customize (edit these files with project-specific values)
# - config.ini: Update credentials, URLs
# - qa.ini: Update environment details
# - Other files: Usually no changes needed
```

### For Agents

**ALWAYS** use this approach instead of generating configs:

```python
# ❌ DON'T DO THIS (generate from scratch)
generate_logger_config()
generate_pytest_config()

# ✅ DO THIS (copy from template)
import shutil
shutil.copy("configuration/templates/logger.ini.template", 
            "src/projects/my_project/configuration/common/logger.ini")
shutil.copy("configuration/templates/pytest.ini.template",
            "src/projects/my_project/pytest.ini")
# ... copy other templates
```

## Template Files

| File | Location | Purpose | Customize? |
|------|----------|---------|------------|
| **logger.ini.template** | `configuration/templates/` | Python logging config | Rarely |
| **pytest.ini.template** | `configuration/templates/` | Pytest runner config | Rarely |
| **config.ini.template** | `configuration/templates/` | App common settings | ✅ Yes |
| **qa.ini.template** | `configuration/templates/` | QA environment | ✅ Yes |
| **conftest.py.template** | `configuration/templates/` | Pytest fixtures | Sometimes |

## Common Customizations

### config.ini
```ini
[urls]
test.baseURI=https://login.salesforce.com  # ← Change for different orgs

[credentials]
username=your_username@example.com         # ← Update
password=your_password                     # ← Update
```

### qa.ini
```ini
[qa_salesforce]
org_id=00D...                             # ← Your org ID
sandbox_type=developer                     # ← Or 'partial', 'full'
api_version=v59.0                         # ← Current API version
```

### logger.ini
Usually no changes needed. Standard configuration works for all projects.

### pytest.ini
Usually no changes needed. May add project-specific markers:
```ini
markers =
    ui: marks tests as UI tests
    bdd: marks tests as BDD tests
    custom_marker: your custom marker  # ← Add if needed
```

### conftest.py
May need to add project-specific fixtures:
```python
@pytest.fixture
def my_custom_fixture():
    # Your custom setup
    yield
    # Your custom teardown
```

## Troubleshooting

### File is empty after copy
```python
# Verify template exists and is not empty
from pathlib import Path
template = Path("configuration/templates/logger.ini.template")
assert template.exists(), "Template not found!"
assert template.stat().st_size > 0, "Template is empty!"

# Re-copy
shutil.copy(str(template), "src/projects/my_project/configuration/common/logger.ini")
```

### Configuration not loading
```python
# Check file paths
config_file = Path("src/projects/my_project/configuration/common/config.ini")
assert config_file.exists(), f"Config not found at {config_file}"
assert config_file.stat().st_size > 0, "Config file is empty!"
```

### Logger not working
1. Verify `logger.ini` is not empty
2. Check `LOGGER_CONFIG_PATH` environment variable
3. Ensure `reports/` directory exists
4. Check `pytest.ini` has `log_cli = true`

## File Locations Reference

```
Repository Root
├── configuration/
│   └── templates/                     ← Template Source (READ ONLY in production)
│       ├── logger.ini.template
│       ├── pytest.ini.template
│       ├── config.ini.template
│       ├── qa.ini.template
│       ├── conftest.py.template
│       └── README.md                  ← Detailed documentation
│
└── src/
    └── projects/
        └── <project_name>/            ← Copy templates here
            ├── configuration/
            │   ├── common/
            │   │   ├── config.ini     ← From config.ini.template
            │   │   └── logger.ini     ← From logger.ini.template
            │   └── environments/
            │       └── qa.ini         ← From qa.ini.template
            ├── tests/
            │   └── conftest.py        ← From conftest.py.template
            └── pytest.ini             ← From pytest.ini.template
```

## Best Practices

1. **Always start with templates** - don't generate from scratch
2. **Copy, don't move** - keep templates intact
3. **Verify after copy** - ensure files are not empty
4. **Customize minimally** - only change project-specific values
5. **Document changes** - note any non-standard modifications
6. **Update templates** - if you improve a config, update the template
7. **Version control** - commit all configuration files

## Agent Workflow

For Salesforce automation agents:

1. **Setup Phase**:
   - Copy all 5 template files to project locations
   - Verify each file is not empty
   - Customize credentials and org details

2. **Browser Phase**:
   - Use Playwright to browse and capture elements
   - Generate Page JSONs from observations
   - Create feature files with scenarios

3. **Code Generation Phase**:
   - Generate Page Objects from Page JSONs
   - Generate step definitions from features
   - **Skip** config file generation (already done in Setup)

4. **Testing Phase**:
   - Run tests using the copied configurations
   - If config issues occur, re-copy from templates

## Additional Resources

- **Detailed Documentation**: `configuration/templates/README.md`
- **Template Files**: `configuration/templates/*.template`
- **Project Setup Instructions**: `.github/instructions/core/03-project-setup.instructions.md`
- **Agent Instructions**: `.cursor/agents/salesforce-automation.agent.md`

## Support

If templates need updates or improvements:
1. Test changes in a project first
2. Update the template file
3. Update this guide
4. Notify team of template changes
