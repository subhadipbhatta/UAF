# Playwright BDD Automation Framework

A comprehensive BDD (Behavior-Driven Development) test automation framework using Playwright and pytest-bdd, integrated with the core automation framework.

## 🎯 Overview

This project demonstrates BDD testing patterns following automation framework guidelines:

- ✅ **BDD Feature Files** - Gherkin syntax for business-readable test scenarios
- ✅ **Playwright Integration** - Modern browser automation and API testing
- ✅ **Framework Integration** - Uses core framework components (logger, config, wrappers)
- ✅ **UI Testing** - Comprehensive browser-based UI test automation
- ✅ **API Testing** - RESTful API testing with Playwright's APIRequestContext
- ✅ **UI-API Integration** - Combined testing scenarios for end-to-end validation
- ✅ **Page Object Pattern** - Maintainable and reusable test components
- ✅ **Comprehensive Reporting** - Detailed test execution logs and reports

## 📁 Project Structure

```
project_playwright_bdd/
├── features/                           # BDD Feature files (Gherkin)
│   ├── login.feature                  # Login scenarios
│   ├── api_user_management.feature    # API CRUD operations
│   └── ui_api_integration.feature     # UI-API integration scenarios
├── tests/
│   ├── conftest.py                    # Test fixtures and configuration
│   └── step_defs/                     # Step definitions
│       ├── test_login_steps.py        # Login step implementations
│       ├── test_api_steps.py          # API step implementations
│       └── test_integration_steps.py  # Integration step implementations
├── api_objects/                        # API path objects (future)
│   └── __init__.py
├── configuration/                      # Configuration files
│   ├── common/
│   │   ├── config.ini                 # Common configuration
│   │   └── logger.ini                 # Logging configuration
│   └── environments/
│       └── qa.ini                     # QA environment config
├── reports/                            # Test execution reports
├── conftest.py                         # Root pytest configuration
├── pytest.ini                          # Pytest settings
├── requirements.txt                    # Python dependencies
└── README.md                          # This file
```

## 🚀 Getting Started

### Prerequisites

1. **Python 3.8+** installed
2. **Framework source code** available
3. **Environment setup**

### Setup Instructions

#### 1. Set PYTHONPATH

**Windows PowerShell:**
```powershell
$env:PYTHONPATH="C:\Users\PawanKumarSingh\hcsc_simplified\src"
```

**Linux/Mac:**
```bash
export PYTHONPATH=/path/to/hcsc_simplified/src
```

#### 2. Install Dependencies

```bash
# Navigate to project directory
cd src/projects/project_playwright_bdd

# Install Python packages
pip install -r requirements.txt

# Install Playwright browsers
playwright install chromium
```

#### 3. Install Framework Dependencies

Make sure the core framework dependencies are installed:
```bash
pip install -r ../../requirements_core.txt
```

## 🧪 Running Tests

### Run All Tests

```bash
pytest tests/ -v
```

### Run Specific Feature

```bash
# Run login tests
pytest tests/step_defs/test_login_steps.py -v

# Run API tests
pytest tests/step_defs/test_api_steps.py -v

# Run integration tests
pytest tests/step_defs/test_integration_steps.py -v
```

### Run by Markers

```bash
# Run smoke tests
pytest -m smoke -v

# Run API tests only
pytest -m api -v

# Run UI tests only
pytest -m ui -v

# Run integration tests
pytest -m integration -v
```

### Run Specific Scenario

```bash
pytest tests/step_defs/test_login_steps.py::test_successful_login_with_valid_credentials -v
```

### Run with HTML Report

```bash
pytest tests/ -v --html=reports/report.html --self-contained-html
```

### Run in Parallel

```bash
pytest tests/ -v -n auto
```

## 📝 Feature Files

### 1. login.feature

Tests user authentication scenarios:
- ✅ Successful login with valid credentials
- ✅ Failed login with invalid credentials
- ✅ Failed login with empty credentials
- ✅ Successful logout
- ✅ Login with different user roles

### 2. api_user_management.feature

Tests API CRUD operations:
- ✅ Get all users
- ✅ Get specific user by ID
- ✅ Create new user
- ✅ Update existing user
- ✅ Partially update user (PATCH)
- ✅ Delete user
- ✅ Handle non-existent resources
- ✅ Search with query parameters
- ✅ Data-driven scenarios

### 3. ui_api_integration.feature

Tests combined UI and API workflows:
- ✅ Verify UI displays API data correctly
- ✅ Create via API, verify in UI
- ✅ Update in UI, verify via API
- ✅ Delete via API, verify in UI
- ✅ Share authentication between UI and API
- ✅ Submit form in UI, validate via API
- ✅ Real-time data updates
- ✅ Error handling
- ✅ Parallel operations
- ✅ Cross-verification between UI and API

## 🔧 Framework Integration

### Logger

```python
from collab.core.utils.logger_factory import LoggerFactory
logger = LoggerFactory.get_logger("BDD_TEST")
logger.info("Test started")
```

### Configuration

```python
from collab.core.utils.config_reader import ConfigReader
ConfigReader.load_all_configs()
base_url = ConfigReader.environment.get("urls", "test.baseURI1.homepage")
```

### Playwright API Client

```python
from collab.restapi.request.playwright_wrapper import PlaywrightAPIWrapper
response = playwright_api_client.get(url)
response.is_status_code(200)
user_data = response.get_json()
```

### Base Page

```python
from collab.ui.base.base_page_playwright import BasePagePlaywright
base_page = BasePagePlaywright(page)
base_page.open_url(url)
```

## 📊 Writing BDD Tests

### 1. Create Feature File

Create `.feature` file in `features/` directory:

```gherkin
Feature: User Registration
  As a new user
  I want to register an account
  So that I can access the application

  Scenario: Successful registration
    Given I am on the registration page
    When I enter valid registration details
    And I submit the registration form
    Then I should see a success message
    And I should receive a confirmation email
```

### 2. Implement Step Definitions

Create step definitions in `tests/step_defs/`:

```python
from pytest_bdd import scenarios, given, when, then, parsers

scenarios('../features/user_registration.feature')

@given('I am on the registration page')
def navigate_to_registration(page, base_page, prop):
    url = prop.environment.get("urls", "test.registration")
    base_page.open_url(url)

@when('I enter valid registration details')
def enter_registration_details(page, test_data):
    page.fill('input[name="username"]', 'newuser')
    page.fill('input[name="email"]', 'newuser@example.com')
    page.fill('input[name="password"]', 'SecurePass123')

@then('I should see a success message')
def verify_success_message(page):
    assert 'success' in page.content().lower()
```

## 🎨 Best Practices

### 1. Use Framework Components

Always use framework's logger, config reader, and wrappers for consistency.

### 2. Descriptive Scenarios

Write clear, business-focused scenarios in feature files.

### 3. Reusable Steps

Create generic, reusable step definitions.

### 4. Test Data Management

Use fixtures and test_data dictionary for sharing data between steps.

### 5. Proper Logging

Log important test actions and verifications.

### 6. Error Handling

Implement proper error handling and meaningful assertions.

## 🔍 Debugging

### Run in Headed Mode

Modify `browser_type_launch_args` in conftest.py:
```python
return {
    'headless': False,  # Show browser
    'slow_mo': 1000,    # Slow down by 1 second
}
```

### Enable Verbose Logging

```bash
pytest tests/ -v -s --log-cli-level=DEBUG
```

### Take Screenshots on Failure

Add to conftest.py:
```python
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        page = item.funcargs.get('page')
        if page:
            page.screenshot(path=f'reports/failure_{item.name}.png')
```

## 📚 Additional Resources

- [Playwright Documentation](https://playwright.dev/python/)
- [pytest-bdd Documentation](https://pytest-bdd.readthedocs.io/)
- [Gherkin Syntax Reference](https://cucumber.io/docs/gherkin/reference/)
- Framework documentation in parent directories

## 🤝 Contributing

Follow the framework's coding standards and patterns:
1. Use framework utilities (logger, config reader)
2. Follow naming conventions
3. Add comprehensive logging
4. Write clear, descriptive scenarios
5. Document complex logic

## 📧 Support

For questions or issues, refer to the framework documentation or contact the framework team.

---

**Framework Version:** 1.0.0  
**Last Updated:** January 2026
