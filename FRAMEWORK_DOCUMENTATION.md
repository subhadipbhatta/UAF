# HCSC Automation Framework Documentation

## Overview

Python + Playwright + pytest framework for **UI**, **API**, and **hybrid UI+API** testing. Supports **BDD** (pytest-bdd with Gherkin) and **pure pytest** (TestClass) paradigms. Uses Page Object Model with JSON-driven code generation.

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           Test Layer                                        │
│  ┌───────────────────────────┐  ┌───────────────────────────┐              │
│  │     BDD Tests             │  │     Pure Pytest Tests     │              │
│  │  ┌────────┐ ┌──────────┐ │  │  ┌──────────────────────┐ │              │
│  │  │Feature │ │Step Defs │ │  │  │ TestClass / test_fn  │ │              │
│  │  │(.feature)│(test_*.py)│ │  │  │    (test_*.py)       │ │              │
│  │  └────────┘ └──────────┘ │  │  └──────────────────────┘ │              │
│  └──────────┬────────────────┘  └──────────┬────────────────┘              │
│             │                               │                              │
│             └──────────────┬────────────────┘                              │
│                            ▼                                               │
│  ┌─────────────────────────────────────────────────────────────┐           │
│  │              Fixtures Layer (conftest.py)                    │           │
│  │   playwright_manager, page, logger, prop, test_data         │           │
│  └──────────────────────────┬──────────────────────────────────┘           │
└──────────────────────────────┼─────────────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                    Page / API Objects Layer                                  │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐            │
│  │  Generated POM  │  │  Path Objects   │  │ Playwright API  │            │
│  │  (pw_pages/)    │  │  (@Methods      │  │ Objects         │            │
│  │  from Page JSON │  │  decorators)    │  │ (api_objects/)  │            │
│  └────────┬────────┘  └────────┬────────┘  └────────┬────────┘            │
└───────────┼─────────────────────┼─────────────────────┼────────────────────┘
            │                     │                     │
            ▼                     ▼                     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         Framework Core (collab/)                            │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐            │
│  │ BasePagePlay-   │  │ RequestWrapper  │  │ PlaywrightAPI   │            │
│  │ wright          │  │ (requests lib)  │  │ Wrapper         │            │
│  └────────┬────────┘  └────────┬────────┘  └────────┬────────┘            │
└───────────┼─────────────────────┼─────────────────────┼────────────────────┘
            │                     │                     │
            ▼                     ▼                     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         Engine Layer                                        │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │              PlaywrightManager (Singleton)                           │   │
│  │     Unified Playwright instance for Browser + API contexts          │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │              Python requests library (for requests-based API)        │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Project Types

| Type | Style | Key Components | Examples |
|------|-------|----------------|----------|
| **BDD UI** | pytest-bdd | features + step_defs + pw_pages | `saucedemo`, `salesforce_health_crm` |
| **BDD API** | pytest-bdd | features + step_defs + api_objects | `project_playwright_bdd` (API features) |
| **BDD UI+API** | pytest-bdd | features + step_defs + pw_pages + api_objects | `project_playwright_bdd` (integration) |
| **Pytest API** | TestClass | path_objects + helpers + Client | `petstore_api`, `Project_A_pytest_api` |
| **Pytest UI** | TestClass | pw_pages + pagejsons | `salesforce_opportunity_mgmt_12` |
| **Pytest UI+API** | TestClass | pw_pages + path_objects | `Project_AA_pytest_ui_api` |

### Standard Project Layout

```
<project_name>/
├── pytest.ini                     # Config + markers
├── features/                      # [BDD] Gherkin feature files
├── tests/
│   ├── conftest.py                # Fixtures & hooks
│   ├── step_defs/                 # [BDD] Step definitions (test_*_steps.py)
│   ├── api/                       # [Pytest API] Test classes (test_*.py)
│   └── test_*.py                  # [Pytest UI] Test classes
├── pageobjects/pw_pages/          # [UI] Generated POM classes
├── pagejsons_playwright/          # [UI] JSON locator definitions
├── path_objects/                   # [Pytest API] Resource classes + Client + helpers
├── api_objects/                    # [BDD API] API service objects
├── configuration/                  # INI configs (common/, environments/)
└── reports/                        # Screenshots, logs, HTML reports
```

---

## Core Components

| Component | Path | Purpose |
|-----------|------|---------|
| **PlaywrightManager** | `collab/ui/utils/playwright_manager.py` | Singleton managing one Playwright instance for both UI and API |
| **ConfigReader** | `collab/core/utils/config_reader.py` | Loads INI configs; access via `prop.common.get(section, key)` / `prop.environment.get(section, key)` |
| **LoggerFactory** | `collab/core/utils/logger_factory.py` | `LoggerFactory.get_logger("NAME")` — configured via `logger.ini` |
| **BasePagePlaywright** | `collab/ui/base/base_page_playwright.py` | Base POM class; provides `self.do` (actions), `self.verify` (verifications), `self.locate` |
| **POM Generator** | `collab/ui/utils/pom_generator/auto_pom_generator_playwright.py` | Generates POM classes from Page JSON files |

---

## UI Testing

### Locator Format

`"locator_type|locator_value"` — e.g. `"css_selector|[data-test='username']"`, `"xpath|//input[@id='user']"`, `"id|username"`

Supported types: `id`, `name`, `css_selector`, `xpath`, `text`, `placeholder`, `role`

### Actions (`self.do`)

`input_text(loc, text)`, `click(loc)`, `double_click(loc)`, `get_text(loc)`, `get_value(loc)`, `clear_value(loc)`, `get_attribute(loc, attr)`, `select_option(loc)`, `drop_down_select_item_by_text(loc, text)`, `drop_down_select_item_by_value(loc, val)`

### Verifications (`self.verify`)

`is_present(loc)`, `is_displayed(loc)`, `is_text(loc, expected)`, `is_value(loc, expected)`, `is_enabled(loc)`, `is_attribute_value(loc, attr, val)`

---

## API Testing

Two approaches available:

### 1. requests-based (Pytest API projects)

Uses `@Methods` decorators on `BasePath` subclasses + `Client` aggregator + `RequestKwargs` builder.

```python
# path_objects/pet.py
class Pet(BasePath):
    @Methods.post(path="/pet")
    def add_pet(self, **kwargs): pass

    @Methods.get(path="/pet/{petId}", path_params=["petId"])
    def get_pet_by_id(self, petId, **kwargs): pass

# path_objects/client.py
class Client:
    def __init__(self, logger, config, history, env, req_kwargs):
        self.req_kwargs = req_kwargs
        self.pet = Pet(self)
        self.pet_helper = PetHelper(self)

# Usage in tests
client.req_kwargs.json = {"name": "doggie", "status": "available"}
res = client.pet.add_pet(**client.req_kwargs.kwargs)
res.is_status_code(200)
client.req_kwargs.reset()
```

**RequestKwargs** — `.json`, `.data`, `.params`, `.headers` (set directly or via `.add_to_*()` methods); always call `.reset()` after use.

**Helpers** — extend resource classes with `perform_*` composite methods (e.g. `perform_create_and_get_id`).

### 2. Playwright-based (BDD / hybrid projects)

Uses `PlaywrightAPIWrapper` sharing the same Playwright instance as browser tests.

```python
api = PlaywrightAPIWrapper(context_manager=playwright_api_context)
response = api.get("/users")
response = api.post("/users", json={"name": "John"})
response.is_status_code(200)
json_data = response.get_json()
```

Validators: `PlaywrightResponseValidator`, `PlaywrightJSONValidator`, `PlaywrightCSVValidator`, `PlaywrightBinaryValidator`

---

## BDD Testing (pytest-bdd)

### Feature File

```gherkin
@smoke @api
Feature: User Management API

  Background:
    Given the API client is initialized

  Scenario: Create a new user
    Given I have user data with name "John" and email "john@example.com"
    When I send a POST request to "/users" endpoint
    Then the response status code should be 201

  Scenario Outline: Validate creation
    When I create user "<name>" with email "<email>"
    Then the status should be <code>
    Examples:
      | name  | email          | code |
      | Alice | alice@test.com | 201  |
```

### Step Definitions

```python
from pytest_bdd import scenarios, given, when, then, parsers

scenarios('../../features/my_feature.feature')

@pytest.fixture
def login_page(page):
    return LoginPage(page)

@given('the user is on the login page')
def go_to_login(page, base_page):
    base_page.open_url("https://www.saucedemo.com")

@when('the user logs in')
def login(login_page):
    login_page.input_text_tb_username_field("standard_user")
    login_page.input_text_tb_password_field("secret_sauce")
    login_page.click_btn_login_button()

@then(parsers.parse('the cart should show {count:d} items'))
def verify_cart(inventory_page, count):
    assert inventory_page.get_text_lb_cart_badge() == str(count)
```

### BDD pytest.ini

```ini
[pytest]
testpaths = tests
bdd_features_base_dir = features/
markers =
    smoke: Smoke tests
    api: API tests
    ui: UI tests
```

### BDD Hooks (in conftest.py)

`pytest_bdd_before_scenario`, `pytest_bdd_after_scenario`, `pytest_bdd_step_error`, `pytest_bdd_step_func_lookup_error` — log scenario/step lifecycle and capture failures.

---

## Pure Pytest Testing

### API Test (TestClass + Client)

```python
class TestPet:
    def test_create_pet(self, client, cleanup_pets):
        client.req_kwargs.json = {"name": "doggie", "status": "available"}
        res = client.pet.add_pet(**client.req_kwargs.kwargs)
        res.is_status_code(200)
        cleanup_pets.append(res.response.json()["id"])
        client.req_kwargs.reset()
```

### UI Test (TestClass + Page Objects)

```python
class TestLogin:
    def test_login(self, page, prop):
        page.goto(prop.common.get("urls", "test.baseURI"))
        login = LoginPage(page)
        login.input_text_tb_username_field("user")
        login.input_text_tb_password_field("pass")
        login.click_btn_login_button()
        assert "dashboard" in page.url
```

### Pytest API pytest.ini

```ini
[pytest]
testpaths = tests/api
markers =
    api: API tests
    smoke: Smoke tests
```

---

## UI + API Integration

The `PlaywrightManager` singleton provides both browser pages and API contexts from one Playwright instance, enabling hybrid tests.

**BDD** — feature files mix UI and API steps; `test_data` dict shares state between them. Fixtures: `page` (UI) + `playwright_api_client` (API).

**Pytest** — single `TestClass` uses both `page` and `client` fixtures to create via API and verify in UI (or vice versa).

---

## Page JSON & POM Generator

### Page JSON Format

```json
[{
  "pageName": "LoginPage",
  "operation": "create",
  "locators": [{
    "elementName": "username_field",
    "elementType": "TextBox",
    "locatorIdentifierType": "css_selector",
    "locatorIdentifierValue": "[data-test='username']",
    "elementActionMethods": "setText,getValue,clearText",
    "elementVerificationMethods": "verifyIsElementPresent,verifyElementValue"
  }]
}]
```

### Key JSON Fields

| Field | Description |
|-------|-------------|
| `elementType` | Determines prefix: `TextBox`→`tb_`, `Button`→`btn_`, `Link`→`link_`, `Label`→`lb_`, `CheckBox`→`cb_`, `RadioButton`→`rb_`, `DropDown`→`dd_`, `ComboBox`→`cmb_`, `Image`→`img_`, `Div`→`div_`, `Option`→`opt_`, `MenuItem`→`mnu_`, `Tab`→`tab_` |
| `elementActionMethods` | Comma-separated: `setText`, `click`, `getText`, `getValue`, `clearText`, `getAttribute` |
| `elementVerificationMethods` | Comma-separated: `verifyIsElementPresent`, `verifyElementText`, `verifyElementValue` |
| `isDynamic` / `dynamicParameter` | Dynamic locators with parameter substitution |
| `waitAction` | `{"type": "wait_for_visible", "timeout": 30000}` |
| `locatorChain` | `first`, `last`, `nth(n)` |

### Generator Commands

```bash
cd src/collab/ui/utils/pom_generator
python auto_pom_generator_playwright.py validate --project_path ../../projects/<project>
python auto_pom_generator_playwright.py write --project_path ../../projects/<project>
```

Custom methods between `# ===== CUSTOM METHODS START =====` and `# ===== CUSTOM METHODS END =====` markers are preserved on regeneration.

---

## Fixtures Reference

### Common (all project types)

| Fixture | Scope | Description |
|---------|-------|-------------|
| `playwright_manager` | session | Starts/disposes Playwright singleton |
| `logger` | session | Framework logger |
| `prop` | session | ConfigReader (`prop.common`, `prop.environment`) |
| `page` | function | Playwright Page |
| `base_page` | function | BasePagePlaywright with `do`/`verify` |

### BDD-specific

| Fixture | Scope | Description |
|---------|-------|-------------|
| `test_data` | function | Dict for sharing state between steps |
| `playwright_api_client` | function | PlaywrightAPIWrapper |
| `playwright_api_context` | session | Playwright API context |

### Pytest API

| Fixture | Scope | Description |
|---------|-------|-------------|
| `client` | function | Client aggregator (path objects + req_kwargs) |
| `config` | session | ConfigReader |
| `env` | session | RequestEnv (key-value state store) |
| `req_kwargs` | session | RequestKwargs builder |

---

## Configuration

**Environment** (`configuration/environments/qa.ini`):

```ini
[urls]
base_url=https://petstore.swagger.io/v2

[credentials]
test.username=testuser
test.password=password123

[browser]
browser=chromium
headless=false
slow_mo=500
```

**Logger** (`configuration/logger.ini`): Standard Python logging config with console + file handlers.

Access: `prop.environment.get("urls", "base_url")` / `prop.common.get("credentials", "username")`

---

## Commands Reference

```bash
# Setup
pip install -r requirements_core.txt && playwright install
$env:PYTHONPATH = "path\to\hcsc_simplified\src"          # Windows
export PYTHONPATH="path/to/hcsc_simplified/src"           # Linux/Mac
cd src/projects/<project_name>

# Run
pytest tests/ -v                                          # All
pytest tests/ -v -m "smoke"                               # By marker
pytest tests/ -v -k "test_create_pet"                     # By name
pytest tests/step_defs/test_login_steps.py -v             # Specific file

# Reports & Debug
pytest tests/ -v --html=reports/report.html --self-contained-html
pytest tests/ -v -s --pdb --tb=long

# Parallel
pytest tests/ -v -n auto
```

---

## Technology Stack

| Component | Technology |
|-----------|------------|
| Language | Python 3.11+ |
| Browser Automation | Playwright 1.40+ |
| Test Framework | pytest 7.3+ |
| BDD | pytest-bdd 6.1+ |
| HTTP Client | requests 2.31+ |
| Reporting | pytest-html, allure-pytest |
| Parallel | pytest-xdist |

---

## Reference Projects

| Type | Project |
|------|---------|
| BDD UI | `src/projects/saucedemo/` |
| BDD API + UI+API | `src/projects/project_playwright_bdd/` |
| Pytest API | `src/projects/petstore_api/` |
| Pytest UI | `src/projects/salesforce_opportunity_mgmt_12/` |
| Framework core | `src/collab/` |
