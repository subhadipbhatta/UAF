# Salesforce Automation Project Template

This is a complete project template for Salesforce automation testing using Playwright and pytest-bdd.

## Project Structure

```
project_template/
├── configuration/           # Configuration files
│   ├── common/
│   │   ├── config.ini      # Common settings
│   │   └── logger.ini      # Logging configuration
│   └── environments/
│       └── qa.ini          # QA environment settings
├── features/               # Gherkin feature files (BDD)
├── pageobjects/           # Page Object Model classes
│   └── pw_pages/          # Playwright page objects
├── pagejsons_playwright/  # Page JSON definitions
├── tests/                 # Test files
│   ├── conftest.py        # Pytest fixtures and hooks
│   └── step_defs/         # BDD step definitions
├── reports/               # Test execution reports
└── pytest.ini            # Pytest configuration

## How to Use This Template

### For Agents

1. **Copy the entire folder**:
   ```bash
   cp -r configuration/project_template src/projects/<project_name>
   ```

2. **Customize configuration** (only these values):
   - `configuration/common/config.ini`: Update credentials, URLs
   - `configuration/environments/qa.ini`: Update org-specific details

3. **Generate test artifacts**:
   - Browse Salesforce and create Page JSONs
   - Generate Page Objects from Page JSONs
   - Create feature files with test scenarios
   - Generate step definitions

### Manual Setup

```bash
# Copy template
PROJECT_NAME="my_salesforce_project"
cp -r configuration/project_template src/projects/$PROJECT_NAME

# Customize config
# Edit src/projects/$PROJECT_NAME/configuration/common/config.ini
# Edit src/projects/$PROJECT_NAME/configuration/environments/qa.ini

# Run tests
cd src/projects/$PROJECT_NAME
pytest tests/
```

## Pre-configured Features

✅ **Logging**: Console + file logging with multiple loggers (TEST, API, UI, BDD_TEST)
✅ **Pytest**: Live console logging, file logging, test markers
✅ **Browser**: Persistent context for Salesforce session management
✅ **Screenshots**: Automatic screenshots on test failure
✅ **Hooks**: BDD scenario hooks for better reporting
✅ **Settings**: Environment-based configuration loading

## Configuration Files

All configuration files are pre-configured and working. Only customize:

### config.ini (Required Changes)
```ini
[credentials]
username=your_username@example.com  # ← Update this
password=your_password              # ← Update this
```

### qa.ini (Optional Changes)
```ini
[qa_salesforce]
org_id=your_org_id                  # ← Update if needed
sandbox_type=developer              # ← Or 'partial', 'full'
```

## Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test
pytest tests/step_defs/test_*.py

# Run with markers
pytest -m salesforce
pytest -m "smoke and not ui"
```

## Directory Placeholders

Empty directories contain `.gitkeep` files to preserve structure. These will be populated during test generation:

- `features/` - Feature files will be created here
- `pageobjects/pw_pages/` - Page Objects will be generated here
- `pagejsons_playwright/` - Page JSON definitions will be created here
- `reports/` - Test reports will be saved here

## Important Notes

- **DO NOT** modify `pytest.ini`, `logger.ini`, or `conftest.py` unless absolutely necessary
- **DO** customize `config.ini` and `qa.ini` for your project
- **Browser data** will be stored in `browser_data/` (auto-created)
- **Test reports** will be stored in `reports/` (auto-created)

## Support

For issues or questions, see:
- `CONFIGURATION_TEMPLATES_GUIDE.md` in repository root
- `.cursor/agents/salesforce-automation.agent.md` for agent instructions
