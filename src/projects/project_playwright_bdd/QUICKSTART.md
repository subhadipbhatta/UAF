# Playwright BDD Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Set Environment Variable

**Windows PowerShell:**
```powershell
$env:PYTHONPATH="C:\Users\PawanKumarSingh\hcsc_simplified\src"
```

**Windows CMD:**
```cmd
set PYTHONPATH=C:\Users\PawanKumarSingh\hcsc_simplified\src
```

**Linux/Mac:**
```bash
export PYTHONPATH=/path/to/hcsc_simplified/src
```

### Step 2: Install Dependencies

```bash
cd src/projects/project_playwright_bdd
pip install -r requirements.txt
playwright install chromium
```

### Step 3: Run Your First Test

```bash
# Run all tests
pytest tests/ -v

# Or use the test runner
run_tests.bat all        # Windows
./run_tests.sh all       # Linux/Mac
```

## 📋 Common Commands

### Run Specific Features

```bash
# Login tests
run_tests.bat login

# API tests
run_tests.bat api

# Integration tests
run_tests.bat integration
```

### Generate Reports

```bash
# HTML report
run_tests.bat report

# View report
start reports/report.html    # Windows
open reports/report.html     # Mac
xdg-open reports/report.html # Linux
```

### Debug Mode

```bash
# Run with detailed logging
run_tests.bat debug

# Or manually
pytest tests/ -v -s --log-cli-level=DEBUG
```

### Parallel Execution

```bash
# Run tests in parallel
run_tests.bat parallel

# Or manually
pytest tests/ -v -n auto
```

## 📝 Writing Your First Test

### 1. Create Feature File

Create `features/my_test.feature`:

```gherkin
Feature: My First Test
  Scenario: Simple test
    Given I navigate to homepage
    When I click the login link
    Then I should see the login form
```

### 2. Create Step Definitions

Create `tests/step_defs/test_my_test_steps.py`:

```python
from pytest_bdd import scenarios, given, when, then

scenarios('../features/my_test.feature')

@given('I navigate to homepage')
def navigate_home(page, base_page):
    base_page.open_url('https://example.com')

@when('I click the login link')
def click_login(page):
    page.click('a:has-text("Login")')

@then('I should see the login form')
def verify_login_form(page):
    assert page.is_visible('form#login')
```

### 3. Run Your Test

```bash
pytest tests/step_defs/test_my_test_steps.py -v
```

## 🎯 BDD Best Practices

### Write User-Focused Scenarios

✅ Good:
```gherkin
Scenario: User can add item to cart
  Given I am viewing a product
  When I click "Add to Cart"
  Then the item should appear in my cart
```

❌ Bad:
```gherkin
Scenario: Test cart functionality
  Given page.goto("/product/123")
  When page.click("#add-to-cart-btn")
  Then assert cart.items.length > 0
```

### Use Scenario Outlines for Data-Driven Tests

```gherkin
Scenario Outline: Login with different users
  When I login with "<username>" and "<password>"
  Then I should see "<message>"

  Examples:
    | username | password | message  |
    | admin    | admin123 | Welcome  |
    | user     | user123  | Hello    |
```

### Keep Steps Reusable

```python
@given('I am logged in')
def logged_in(page, base_page):
    # Reusable across multiple scenarios
    base_page.open_url('/login')
    page.fill('#username', 'testuser')
    page.fill('#password', 'password123')
    page.click('#submit')
```

## 🔍 Troubleshooting

### Tests Not Finding Framework Modules

**Solution:** Make sure PYTHONPATH is set correctly
```powershell
$env:PYTHONPATH="C:\Users\PawanKumarSingh\hcsc_simplified\src"
```

### Playwright Not Found

**Solution:** Install Playwright browsers
```bash
playwright install chromium
```

### Step Definition Not Found

**Solution:** 
1. Check that scenario name matches
2. Ensure step definition is imported
3. Verify `scenarios()` call includes correct feature file

### Configuration Not Loading

**Solution:**
1. Check configuration files exist in `configuration/` folder
2. Verify file names: `config.ini`, `logger.ini`, `qa.ini`
3. Check file format (INI syntax)

## 📚 Next Steps

1. **Explore Examples**: Check the existing feature files
2. **Read Framework Docs**: Understand core components
3. **Add More Tests**: Create your own feature files
4. **Customize Config**: Modify configuration files for your needs
5. **Advanced Features**: Explore parallel execution, reporting, etc.

## 🆘 Getting Help

- Check [README.md](README.md) for detailed documentation
- Review existing test examples
- Refer to [Playwright Docs](https://playwright.dev/python/)
- Check [pytest-bdd Docs](https://pytest-bdd.readthedocs.io/)

---

Happy Testing! 🎉
