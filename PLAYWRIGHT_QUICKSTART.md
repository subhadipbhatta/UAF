# Playwright Integration - Quick Start Guide

## Overview

Playwright automation support has been successfully added to the framework alongside the existing Selenium implementation. Both automation tools can coexist and be used side-by-side.

## What Was Implemented

### 1. Core Infrastructure
- **PlaywrightBrowser** (`src/collab/ui/utils/playwright_browser.py`) - Browser initialization and management
- **BasePagePlaywright** (`src/collab/ui/base/base_page_playwright.py`) - Base page class for Playwright
- **BaseActionsPlaywright** (`src/collab/ui/base/base_actions_playwright.py`) - Common action methods
- **BaseVerificationsPlaywright** (`src/collab/ui/base/base_verifications_playwright.py`) - Verification methods
- **LocatorPlaywright** (`src/collab/ui/base/base_locator_playwright.py`) - Locator parsing and handling

### 2. POM Generator
- **constants_playwright.py** - Constants and templates for Playwright POM generation
- **auto_pom_generator_playwright.py** - Automatic POM generator for Playwright
- Reads from: `pagejsons_playwright/` directory
- Generates to: `pageobjects/pw_actions/` and `pageobjects/pw_verifications/`

### 3. Test Integration
- **conftest_playwright.py** - Pytest fixtures for Playwright tests
- **test_the_internet_playwright.py** - Example Playwright test file
- **form_details_the_internet.json** - Example Playwright page JSON

### 4. Documentation
- Updated **README.md** with comprehensive Playwright documentation
- Installation instructions
- POM generation guide
- Test execution examples
- Comparison tables

## Quick Start

### Step 1: Install Playwright

```bash
# Install Playwright library (already in requirements_core.txt)
pip install playwright

# Install browser binaries
playwright install
```

### Step 2: Create Playwright Page JSONs

Create a `pagejsons_playwright` directory in your project and add JSON files with CSS-based selectors:

```json
{
  "pageName": "HomePage",
  "operation": "create",
  "parentClassName": "NA",
  "childClassNames": "NA",
  "locators": [
    {
      "elementName": "username_input",
      "elementType": "TextBox",
      "locatorIdentifierType": "css_selector",
      "locatorIdentifierValue": "#username",
      "elementActionMethods": "setText,getValue",
      "elementVerificationMethods": "verifyIsElementPresent"
    }
  ]
}
```

### Step 3: Generate Playwright POMs

```bash
cd src/projects/Project_AA_pytest_ui_api
python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
```

### Step 4: Write Playwright Tests

```python
def test_example(self, page, prop):
    """Use 'page' fixture instead of 'driver'"""
    from projects.Project_AA_pytest_ui_api.pageobjects.pw_actions.HomePage import HomePage
    
    home = HomePage(page)
    home.open_url("https://example.com")
    home.setText_tb_username_input("testuser")
```

### Step 5: Run Playwright Tests

```bash
pytest tests/ui/test_the_internet_playwright.py -v
```

## Key Differences: Selenium vs Playwright

| Aspect | Selenium | Playwright |
|--------|----------|------------|
| **Fixture** | `driver` | `page` |
| **Conftest** | `conftest.py` | `conftest_playwright.py` |
| **Base Class** | `BasePage` | `BasePagePlaywright` |
| **POM Generator** | `auto_pom_generator.py` | `auto_pom_generator_playwright.py` |
| **JSON Directory** | `pagejsons/` | `pagejsons_playwright/` |
| **POM Output** | `pageobjects/actions/` | `pageobjects/pw_actions/` |
| **Selector Type** | XPath preferred | CSS preferred |
| **Browser Init** | `Browser.get_driver()` | `PlaywrightBrowser.get_page()` |

## Supported Selector Types

Playwright supports all Selenium selectors plus additional modern selectors:

- `css_selector` - CSS selectors (recommended)
- `xpath` - XPath expressions
- `id` - Element ID
- `role` - ARIA role selector (Playwright-specific)
- `text` - Text content selector (Playwright-specific)
- `data-testid` - Data-testid attribute (Playwright best practice)
- `name`, `class_name`, `tag_name` - Standard HTML attributes

## Configuration

Add to your properties file:

```properties
# Playwright Settings
test.playwright.browser=chromium
test.playwright.headless=false
test.environment=local
```

## Benefits of Playwright

1. **Faster execution** - Built-in auto-waiting and parallel browser contexts
2. **Modern selectors** - CSS, role, and text-based selectors
3. **Better reliability** - Smart waiting mechanisms reduce flakiness
4. **Network control** - Request/response interception capabilities
5. **Multiple browsers** - Chromium, Firefox, and Webkit support
6. **Screenshots & videos** - Built-in recording capabilities

## Migration Path

You can gradually migrate from Selenium to Playwright:

1. **Keep existing Selenium tests** - They continue to work unchanged
2. **Create Playwright versions** - Add parallel Playwright tests
3. **Compare and validate** - Ensure both produce same results
4. **Gradually transition** - Move tests to Playwright at your pace

## File Structure

```
src/
├── collab/
│   └── ui/
│       ├── base/
│       │   ├── base_page_playwright.py
│       │   ├── base_actions_playwright.py
│       │   ├── base_verifications_playwright.py
│       │   └── base_locator_playwright.py
│       └── utils/
│           ├── playwright_browser.py
│           └── pom_generator/
│               ├── constants_playwright.py
│               └── auto_pom_generator_playwright.py
└── projects/
    └── Project_AA_pytest_ui_api/
        ├── pagejsons_playwright/
        │   └── form_details_the_internet.json
        ├── pageobjects/
        │   ├── pw_actions/
        │   └── pw_verifications/
        └── tests/
            └── ui/
                ├── conftest_playwright.py
                └── test_the_internet_playwright.py
```

## Next Steps

1. Review the example files in `Project_AA_pytest_ui_api`
2. Create your own Playwright page JSONs
3. Generate POMs using the Playwright generator
4. Write Playwright tests using generated page objects
5. Run and compare with existing Selenium tests

## Support

For issues or questions:
- Check the README.md for detailed documentation
- Review example tests in `test_the_internet_playwright.py`
- Compare with Selenium implementation for reference

## Notes

- Playwright requires browser binaries to be installed separately (`playwright install`)
- Generated POMs inherit from `BasePagePlaywright` and use `page` instead of `driver`
- Both Selenium and Playwright can run in the same test suite
- Use CSS selectors in Playwright JSONs for best results
