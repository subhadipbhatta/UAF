# Configuration Templates

This directory contains template configuration files for Salesforce automation projects.

## Purpose

These templates provide standardized, working configurations that agents can copy to new projects instead of generating from scratch. This ensures:

1. **Consistency** across all projects
2. **Reliability** - templates are pre-tested and working
3. **Speed** - faster project setup
4. **Maintainability** - single source of truth for configurations

## Available Templates

### 1. `logger.ini.template`
**Purpose**: Logging configuration for Python logging module
**Copy to**: `src/projects/<project_name>/configuration/common/logger.ini`
**Features**:
- Console and file handlers
- Multiple loggers (TEST, API, UI, BDD_TEST)
- Detailed and simple formatters
- DEBUG level for file, INFO for console

### 2. `pytest.ini.template`
**Purpose**: Pytest test runner configuration
**Copy to**: `src/projects/<project_name>/pytest.ini`
**Features**:
- Live console logging enabled
- File logging to reports/pytest.log
- Standard test markers (ui, bdd, smoke, regression, salesforce)
- Optimized addopts for Salesforce automation

### 3. `config.ini.template`
**Purpose**: Common application configuration
**Copy to**: `src/projects/<project_name>/configuration/common/config.ini`
**Features**:
- Salesforce URLs and credentials
- Browser settings
- Timeout configurations

### 4. `qa.ini.template`
**Purpose**: Environment-specific configuration for QA
**Copy to**: `src/projects/<project_name>/configuration/environments/qa.ini`
**Features**:
- QA environment URLs
- Environment-specific credentials
- QA-specific Salesforce org details

### 5. `conftest.py.template`
**Purpose**: Pytest fixtures and hooks for Salesforce automation
**Copy to**: `src/projects/<project_name>/tests/conftest.py`
**Features**:
- Persistent browser context for session management
- Automatic screenshot on test failure
- BDD scenario hooks
- Pre-configured fixtures for browser, page, and settings

## Usage Instructions for Agents

### For New Projects

When creating a new Salesforce automation project, follow these steps:

1. **Copy template files** to the project structure:
   ```
   src/projects/<project_name>/
   ├── configuration/
   │   ├── common/
   │   │   ├── config.ini      (from config.ini.template)
   │   │   └── logger.ini      (from logger.ini.template)
   │   └── environments/
   │       └── qa.ini          (from qa.ini.template)
   ├── tests/
   │   └── conftest.py         (from conftest.py.template)
   └── pytest.ini              (from pytest.ini.template)
   ```

2. **Customize** the copied files:
   - Update credentials in `config.ini`
   - Modify Salesforce org details in `qa.ini`
   - Adjust browser settings if needed
   - Add project-specific fixtures to `conftest.py`

3. **Do NOT** generate these files from scratch unless there's a specific requirement that templates don't cover

### For Existing Projects

If configuration files are missing or corrupted:

1. **Copy the appropriate template** from `configuration/templates/`
2. **Restore or merge** with any project-specific customizations
3. **Verify** settings match project requirements

### Modification Guidelines

#### When to Modify Templates
- Adding new project-specific loggers
- Changing timeout values for specific projects
- Adding custom pytest markers
- Adding environment-specific settings

#### When to Update Templates
If you make improvements that should be standardized:
1. Test the changes in the project
2. Update the template file
3. Document the change in this README
4. Consider updating other projects to use the new template

## Configuration File Relationships

```
config.ini          → Common settings for all environments
qa.ini              → QA environment overrides
logger.ini          → Logging configuration (independent)
pytest.ini          → Test runner configuration (uses logger.ini)
conftest.py         → Pytest fixtures (uses config.ini, qa.ini)
```

## Best Practices

1. **Always use templates** as the starting point
2. **Document customizations** in project-specific README
3. **Keep templates updated** with improvements
4. **Test changes** before updating templates
5. **Version control** all configuration files

## Common Modifications by Project Type

### Salesforce Lightning Projects
- ✅ Use default templates as-is
- Modify: Salesforce org ID, credentials, API version

### Salesforce Classic Projects
- Modify: Add `salesforce.ui_type=classic` to config.ini
- Adjust: Wait times may need to be longer

### API-Only Projects
- Modify: Remove UI-related fixtures from conftest.py
- Adjust: Focus on API loggers in logger.ini

## Troubleshooting

### Logger not working
- ✅ Verify `LOGGER_CONFIG_PATH` environment variable points to logger.ini
- ✅ Check that all logger sections match handlers
- ✅ Ensure `reports/` directory exists

### Pytest not finding tests
- ✅ Verify `pytest.ini` is in project root
- ✅ Check `testpaths` points to correct directory
- ✅ Ensure test files match `python_files` pattern

### Browser not persisting session
- ✅ Verify `conftest.py` uses `launch_persistent_context`
- ✅ Check `browser_data` directory has write permissions
- ✅ Clear `browser_data` if session is corrupted

## Agent Instructions

**IMPORTANT**: When setting up a new Salesforce automation project:

1. **READ** this README first
2. **COPY** templates from `configuration/templates/` to appropriate locations
3. **CUSTOMIZE** only project-specific values (credentials, org IDs, etc.)
4. **DO NOT** generate configuration files from scratch
5. **VERIFY** all copied files are valid and not corrupted
6. **TEST** the configuration before running automation

This approach ensures consistency, reliability, and faster project setup.
