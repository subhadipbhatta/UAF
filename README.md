# READ ME

## Overview

This is a hybrid test automation framework supporting both Selenium and Playwright for UI automation, along with REST API testing capabilities. The framework provides automatic Page Object Model (POM) generation from JSON definitions.

## Supported Automation Tools

- **Selenium WebDriver** - Traditional browser automation
- **Playwright** - Modern, fast, and reliable browser automation
- **REST API** - API testing with requests library

# TODO
- clean browser.py
- create test project to test all actions and verifications. 
- refactor to remove hard coded path in pom generator
- 
# Prerequisite

- Python - 3.6+
- Playwright (for Playwright tests) - See installation instructions below


# Environment Setup

## Selenium Setup

- Please run "start.sh" from the root dir to create/activate virtual environment and installing required packages using requirements file.
It will ask for environment name and if you want to create new or activate existing. In case of new, it will install the requirements also.

## Playwright Setup

After setting up the Python environment, install Playwright:

```bash
# Install Playwright library
pip install playwright

# Install Playwright browsers
playwright install

# Install specific browsers only (optional)
playwright install chromium
playwright install firefox
playwright install webkit
```

Note: Playwright browsers are installed separately from the Python package and require ~300MB per browser.

# Product Dir Setup

- Create a project directory inside src/projects dir using provided sample projects directory.
- Make sure that create project dir should have provided "properties" and "reports" dir and its content.

# POM Generation

## Selenium POM Generation

- To generate the Selenium POM we need page.json file containing locators and actions method info. Please refer the provided sample files.
- Place the page json files in "pagejsons" dir in project dir and execute below commands.
NOTE:  MAKE SURE TO RUN BELOW COMMAND FROM THE PATH WHERE configuration and reports dir are present.
- To validate the pom json are valid execute following command from project root dir.
    python <path_to_collab_dir>/collab pom validate
6. To generate the Page objects at the desired place as per config using following command when no error occurred in validation
    python <path_to_collab_dir>/collab pom write
7.  POM_SUPPORTED_COMMANDS = {"validate":"to read the json file and validating it",
                              "write":"top write the output files after reading and validating the json files",
                              "v":"shortcut for validate command",
                              "w":"shortcut for write command",
                              "help":"To show the available command"}

## Playwright POM Generation

Playwright uses a separate POM generator that reads from `pagejsons_playwright` directory and generates POMs in `pageobjects/pw_actions` and `pageobjects/pw_verifications` directories.

### JSON Schema for Playwright

Playwright page JSONs support additional selector types optimized for modern web automation:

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
    },
    {
      "elementName": "login_button",
      "elementType": "Button",
      "locatorIdentifierType": "role",
      "locatorIdentifierValue": "button[name='Login']",
      "elementActionMethods": "click",
      "elementVerificationMethods": "verifyIsElementPresent"
    }
  ]
}
```

### Supported Selector Types for Playwright

- `id` - Element ID (converted to CSS selector)
- `css_selector` or `css` - CSS selectors (recommended for Playwright)
- `xpath` - XPath expressions
- `text` - Text content selector
- `role` - ARIA role selector (Playwright-specific)
- `data-testid` or `testid` - Data-testid attribute (Playwright best practice)
- `name` - Name attribute
- `class_name` - Class name
- `tag_name` - HTML tag name
- `link_text` - Link text
- `partial_link_text` - Partial link text

### Generate Playwright POMs

```bash
# Navigate to your project directory
cd src/projects/Project_AA_pytest_ui_api

# Create pagejsons_playwright directory and add your JSON files
mkdir pagejsons_playwright

# Validate Playwright page JSONs
python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py validate

# Generate Playwright Page Objects
python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
```

Generated files will be created in:
- `pageobjects/pw_actions/` - Action classes (page interactions)
- `pageobjects/pw_verifications/` - Verification classes (assertions)

### Playwright vs Selenium JSON Comparison

**Key Differences:**
1. **Selector Preference**: Playwright JSONs prefer CSS selectors over XPath
2. **Modern Selectors**: Playwright supports `role`, `text`, and `data-testid` selectors
3. **Directory Structure**: Playwright POMs go to `pw_actions/` and `pw_verifications/`
4. **Base Class**: Playwright POMs inherit from `BasePagePlaywright` instead of `BasePage`

**Example Comparison:**

Selenium JSON:
```json
{
  "elementName": "login_button",
  "locatorIdentifierType": "xpath",
  "locatorIdentifierValue": "//button[@id='login']"
}
```

Playwright JSON (recommended):
```json
{
  "elementName": "login_button",
  "locatorIdentifierType": "css_selector",
  "locatorIdentifierValue": "#login"
}
```

Or using Playwright's role selector:
```json
{
  "elementName": "login_button",
  "locatorIdentifierType": "role",
  "locatorIdentifierValue": "button[name='Login']"
}
```




# Pytest Execution

1. Commands to run


### Running Tests:
 | pytest -v -s tests/test_file |

### To run test and get Junitxml report, which can be understood by Jenkins and other tools. (Make sure to use / for linux based and \\ for windows based path.)
 | pytest --junitxml=reports/junitxml/report.xml

### To run test get simple html report - using pytest-html (https://pytest-html.readthedocs.io/en/latest/user_guide.html)
 | pytest <test_file/dir> --html=reports/pytest_html/report.html --self-contained-html

### To run test and update results in reportportal - (make sure to uncomment reporting portal's fixture in conftest.ini)
 | pytest <test_file/dir> --reportportal

### To run test and get allure report -
 | pytest <test_file/dir> --alluredir=reports/allure_reports         (make sure to install allure and allure-pytest)
 | allure serve reports/allure_reports  |


### To run Behave test and get allure report -
behave features -f allure_behave.formatter:AllureFormatter -o reports/allure_reports
| allure serve reports/allure_reports  |                   (make sure to install allure and allure-behave)

### To run Behave test and update results in reportportal -
behave features -D rp_enable=True -D step_based=True


## Running Playwright Tests

Playwright tests use the `page` fixture instead of the `driver` fixture.

### Run Playwright Tests

```bash
# Run all Playwright tests
pytest tests/ui/test_the_internet_playwright.py -v

# Run specific Playwright test
pytest tests/ui/test_the_internet_playwright.py::TestTheInternetPlaywright::test_basic_playwright_functionality -v

# Run with specific browser (configure in properties)
# Set test.playwright.browser=chromium (or firefox, webkit)

# Run in headless mode (configure in properties)
# Set test.playwright.headless=true
```

### Playwright vs Selenium Test Comparison

| Feature | Selenium | Playwright |
|---------|----------|------------|
| **Fixture** | `driver` | `page` |
| **Conftest** | `conftest.py` | `conftest_playwright.py` |
| **Base Class** | `BasePage` | `BasePagePlaywright` |
| **POM Directory** | `pageobjects/actions/` | `pageobjects/pw_actions/` |
| **JSON Directory** | `pagejsons/` | `pagejsons_playwright/` |
| **Browser Support** | Chrome, Firefox, Edge | Chromium, Firefox, Webkit |
| **Selector Preference** | XPath | CSS/Role/Text |
| **Screenshot** | `driver.save_screenshot()` | `page.screenshot()` |

### Example Playwright Test

```python
import pytest
from collab.core.utils.logger_factory import LoggerFactory

logger = LoggerFactory.get_logger("TEST")

class TestExample:
    
    def test_basic_playwright(self, page, prop):
        """Playwright test using the 'page' fixture"""
        base_url = prop.environment.get("urls", "test.baseURI3.theinternet.home")
        
        # Navigate to page
        page.goto(base_url)
        
        # Verify page title
        title = page.title()
        assert "The Internet" in title
        
        # Interact with elements
        h2_element = page.locator("h2")
        assert h2_element.is_visible()
        
        logger.info("Test completed successfully")
```

### Using Generated Playwright POMs

```python
from projects.Project_AA_pytest_ui_api.pageobjects.pw_actions.HomePage import HomePage
from projects.Project_AA_pytest_ui_api.pageobjects.pw_verifications.HomePageVerification import HomePageVerification

class TestWithPOM:
    
    def test_with_generated_pom(self, page, prop):
        # Initialize page objects with 'page' instead of 'driver'
        home = HomePage(page)
        home_verify = HomePageVerification(page)
        
        # Use generated methods
        base_url = prop.environment.get("urls", "test.baseURI3.theinternet.home")
        home.open_url(base_url)
        
        # Action methods
        home.setText_tb_form_username("testuser")
        home.click_btn_login()
        
        # Verification methods
        assert home_verify.is_present_lb_welcome_message() is True
```

## Configuration for Playwright

Add Playwright-specific configuration to your properties files:

```properties
# Browser settings for Playwright
test.playwright.browser=chromium
# Options: chromium, firefox, webkit

test.playwright.headless=false
# Options: true, false

test.environment=local
# Options: local, remote
```





# Naming Conventions

action methods:
- <action>_element_name
    actions - get - to get response
            - input - input in ui element
            - set - set something
            - click - click on anything