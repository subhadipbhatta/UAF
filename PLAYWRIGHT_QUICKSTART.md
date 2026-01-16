# Playwright Integration - Quick Start Guide

## Overview

The framework now uses Playwright exclusively for UI automation, providing modern, fast, and reliable browser automation. Playwright supports multiple browsers (Chromium, Firefox, Webkit) with a consistent API.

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

## Key Features: Playwright

| Aspect | Details |
|--------|---------|
| **Fixture** | `page` - Playwright Page object |
| **Conftest** | `conftest.py` with Playwright fixtures |
| **Base Class** | `BasePagePlaywright` |
| **POM Generator** | `auto_pom_generator_playwright.py` |
| **JSON Directory** | `pagejsons_playwright/` |
| **POM Output** | `pageobjects/pw_actions/` and `pw_verifications/` |
| **Selector Type** | CSS, Role, Text, XPath, Test ID |
| **Browser Init** | `PlaywrightBrowser.get_page()` |

## Supported Selector Types

Playwright supports multiple modern selector types:

- `css_selector` - CSS selectors (recommended)
- `xpath` - XPath expressions
- `id` - Element ID
- `role` - ARIA role selector (Playwright-specific)
- `text` - Text content selector (Playwright-specific)
- `test_id` - Data-testid attribute (Playwright-specific)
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

## Playwright Advantages

Playwright provides several benefits over traditional automation tools:
- **Auto-wait** - Automatically waits for elements to be ready
- **Modern selectors** - CSS, text, role-based selectors
- **Multi-browser** - Chromium, Firefox, Webkit support
- **Fast execution** - Parallel test execution
- **Network control** - Mock and intercept network requests
- **Screenshot & video** - Built-in recording capabilities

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

1. Review the example files in `Project_D_playwright_ui_api_demo`
2. Create your own Playwright page JSONs
3. Generate POMs using the Playwright generator
4. Write Playwright tests using generated page objects
5. Run tests and review results

## Support

For issues or questions:
- Check the README.md for detailed documentation
- Review example tests in `Project_D_playwright_ui_api_demo`
- See `PLAYWRIGHT_API_README.md` for API testing with Playwright

## Notes

- Playwright requires browser binaries to be installed separately (`playwright install`)
- Generated POMs inherit from `BasePagePlaywright` and use `page` fixture
- Use CSS selectors in Playwright JSONs for best results
- Playwright supports both UI and API testing in the same session
