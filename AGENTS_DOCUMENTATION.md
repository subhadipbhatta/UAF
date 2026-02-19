# HCSC Automation Agents

## Agent Overview

| Agent | Status | Purpose |
|-------|--------|---------|
| [Web App Automation](#web-app-automation) | Complete | Browse live web apps, capture locators, generate Page JSONs + POM + pytest tests |
| [Salesforce Automation](#salesforce-automation) | Complete | Browse live Salesforce orgs, automate Lightning scenarios, generate pytest tests |
| [API Automation](#api-automation) | Complete | Parse Swagger/OpenAPI specs, generate path objects + pytest API tests |
| [Selenium-to-Pytest](#selenium-to-pytest) | Complete | Convert Java/Selenium/TestNG code to Python/Playwright pytest tests |
| [Playwright Test Planner](#playwright-test-planner) | In Progress | Explore live apps, design comprehensive test plans |
| [Playwright Test Generator](#playwright-test-generator) | In Progress | Convert test plans into plain-language scenarios for completed agents |
| [Test Debug Agent](#test-debug-agent) | In Progress | Debug pytest failures post-generation, fix locators/flow, re-run until green |
| [Playwright Test Healer](#playwright-test-healer) | In Progress | Variant of Test Debug Agent for TypeScript/Playwright tests |

---

## Completed Agents

### Web App Automation

**File:** `.github/agents/web-app-automation.agent.md`
**Tools:** MCP Playwright, execute, read, edit, search

Browses live web applications using MCP Playwright, automates user-provided scenarios, and generates complete test artifacts.

**Workflow:**
1. **Analyze & Plan** — Parse scenario, identify pages, create TODO list. For new projects, scaffolds from template.
2. **Browse & Capture** — For each page: navigate, snapshot, create/update Page JSON with verified XPath locators, validate JSON, automate actions via MCP Playwright. Mandatory for every scenario (never skip live browsing).
3. **Generate POM** — Run `auto_pom_generator_playwright.py write` to produce page objects.
4. **Generate Tests** — Pure pytest `TestClass` pattern. One file per functional area (checkout, cart, login, etc.). Uses `page` + `prop` fixtures, `logger.info("Step: ...")` logging, POM method calls.
5. **Generate conftest.py** — UI fixtures (`page`, `prop`, screenshot-on-failure) and optionally API fixtures.
6. **Validate** — Run artifact validator, generate `reports/generation_summary.md`.

**Output:** `pagejsons_playwright/*.json` + `pageobjects/pw_pages/*.py` + `tests/test_*.py` + `tests/conftest.py`

**Supports:** UI testing, API scaffolding (path_objects + `@Methods`), incremental updates to existing projects.

---

### Salesforce Automation

**File:** `.github/agents/salesforce-automation.agent.md`
**Tools:** MCP Playwright, execute, read, edit, search

Specialized for Salesforce Lightning. Handles Lightning-specific DOM patterns (comboboxes, dynamic elements, `lightning-*` components).

**Workflow:** Same 6-phase structure as Web App Automation, with Salesforce-specific additions:
- **DOM Element Verification** — Every locator is tested via `evaluate()` before adding to JSON.
- **Persistent browser profile** — Uses `--user-data-dir` for Salesforce session persistence.
- **Combobox handling** — Distinguishes regular comboboxes (`data-value`) from searchable comboboxes (`lightning-base-combobox-formatted-text[@title]`). Searchable comboboxes use character-by-character typing (`input_text_slow`).
- **URL navigation** — Always navigates via URL, never uses app launcher/search.
- **Wait strategy** — `page.wait_for_url("**/lightning/**")` after login; never `networkidle`.

**Output:** Same as Web App Automation, tailored for Salesforce Lightning pages.

---

### API Automation

**File:** `.github/agents/api-automation.agent.md`
**Tools:** execute, read, edit, search

Reads Swagger/OpenAPI specs and generates complete API test suites using the requests-based pattern.

**Workflow:**
1. **Fetch & Parse Swagger** — Derive spec URL, fetch JSON, extract tags/paths/schemas, group endpoints by resource.
2. **Generate Path Objects** — One `BasePath` subclass per resource tag with `@Methods.get/post/put/delete` decorators. Method names derived from `operationId` (camelCase to snake_case).
3. **Generate Helpers** — For resources with POST+DELETE: `perform_create_and_get_id()`, `perform_delete_by_id()`.
4. **Generate Client** — Aggregates all resource objects and helpers.
5. **Generate Tests** — One `TestClass` per resource. CRUD tests: `test_create_*`, `test_get_*`, `test_update_*`, `test_delete_*`. Cleanup fixtures, `logger.info("Step: ...")`, `res.is_status_code(...)` assertions.
6. **Generate conftest.py** — Fixtures: `logger`, `config`, `history`, `env`, `req_kwargs`, `client`.
7. **Validate** — Import check, file verification, `reports/generation_summary.md`.

**Output:** `path_objects/*.py` + `path_objects/helpers/*_helper.py` + `path_objects/client.py` + `tests/api/test_*.py` + `tests/api/conftest.py` + `configuration/environments/qa.ini`

**Supports:** Incremental updates — adds new endpoints/tests to existing projects without removing existing code.

---

### Selenium-to-Pytest

**File:** `.github/agents/selenium-to-pytest.agent.md`
**Tools:** execute, read, search

Converts Java/Selenium/TestNG test code into Python/Playwright pytest tests.

**Workflow:**
1. **Parse Java** — Extract page objects (`By.*` locators, action methods), test classes (`@Test`, `@DataProvider`, `@BeforeMethod`), assertions, reporting annotations (`@Epic`, `@Feature`, `@Severity`).
2. **Generate Page JSONs** — Convert `By.xpath/id/cssSelector/name` to framework locator format. Infer `elementType` from usage patterns (`sendKeys` → TextBox, `click` on `<button>` → Button).
3. **Generate POM** — Run `auto_pom_generator_playwright.py write`.
4. **Generate Tests** — Convert Java test methods to pytest. Mappings: `@Test` → `def test_*`, `@DataProvider` → `@pytest.mark.parametrize`, `Assert.assertEquals` → `assert ==`, `driver.get()` → `page.goto()`, `WebDriverWait` → Playwright auto-wait (removed).
5. **Configure Reporting** — Map screenshot config, add pytest markers from `@Epic`/`@Severity` annotations.
6. **Generate conftest.py** — UI fixtures with screenshot capture.
7. **Validate** — Artifact validator, `reports/generation_summary.md`.

**CSS-to-XPath:** Auto-converts simple patterns (`#id`, `.class`, `tag[attr]`). Flags complex selectors (`:nth-child`, combinators) with `# TODO: Verify XPath conversion` comments.

**Output:** `pagejsons_playwright/*.json` + `pageobjects/pw_pages/*.py` + `tests/test_*.py` + `tests/conftest.py`

---

## Common Patterns Across Completed Agents

**Instruction Lazy Loading** — All agents use a `GUARD → LOAD → SCOPE → EXECUTE → FLUSH` lifecycle for `.github/instructions/*.instructions.md` files. Instructions are loaded only at specific triggers and discarded immediately after use.

**Execution Mode** — Autonomous (no prompts), auto-fix up to 3-5 retries, code-only (no docs except summary report).

**Output Format** — Pure pytest (`class TestX` / `def test_*`). Never BDD. No feature files or step definitions.

**Validation** — Every agent validates Page JSONs before POM generation and runs an artifact validator at the end.

**Summary Report** — Each agent generates `reports/generation_summary.md` with pages captured, tests generated, validation status, and run commands.

---

## In-Progress Agents & Pipeline

### Pipeline Flow

```
┌──────────────┐    ┌──────────────┐    ┌──────────────────────┐    ┌──────────────┐
│  Test        │    │  Test        │    │  Completed Agents     │    │  Test Debug  │
│  Planner     │───▶│  Generator   │───▶│                       │───▶│  Agent       │
│              │    │              │    │  Web App Automation   │    │              │
│  Explore app │    │  Translate   │    │  Salesforce Automation│    │  Run tests   │
│  Design test │    │  plan into   │    │  API Automation       │    │  Fix locator │
│  plan (.md)  │    │  plain-lang  │    │  Selenium-to-Pytest   │    │  & flow bugs │
│              │    │  scenarios   │    │                       │    │  Re-run till │
│              │    │  for agents  │    │  Generate artifacts:  │    │  green       │
│              │    │              │    │  Page JSON + POM +    │    │              │
│              │    │              │    │  pytest + conftest     │    │              │
└──────────────┘    └──────────────┘    └──────────────────────┘    └──────────────┘
```

**Flow:** Planner explores the app and produces a test plan → Generator converts plan items into plain-language scenarios that completed agents understand → Completed agents generate all framework artifacts (Page JSONs, POM classes, pytest tests) → Test Debug Agent runs the generated tests, diagnoses failures, fixes locators/flow, and re-runs until green.

---

### Playwright Test Planner

**File:** `.github/agents/playwright-test-planner.agent.md`
**Tools:** Playwright MCP (browse, snapshot, interact), `planner_setup_page`, `planner_save_plan`
**Model:** Claude Sonnet 4

Explores live web applications and creates comprehensive test plans.

**Current Capability:**
- Navigates and explores app UI via browser tools
- Maps user flows and identifies interactive elements
- Designs scenarios covering happy path, edge cases, error handling, and validation
- Outputs structured markdown test plans with numbered steps, expected outcomes, and success criteria

**Roadmap:**
- Integrate with collab framework Page JSON format for locator discovery during planning
- Support multi-page flow planning with dependency tracking
- Add coverage analysis (identify untested areas from existing test suites)
- Priority-based scenario ordering (critical path first)
- Output format standardization to feed directly into Test Generator

---

### Playwright Test Generator

**File:** `.github/agents/playwright-test-generator.agent.md`
**Tools:** Playwright MCP (click, type, navigate, verify), `generator_setup_page`, `generator_read_log`, `generator_write_test`
**Model:** Claude Sonnet 4

Bridges the gap between test plans and completed agents. Takes structured test plan items and translates them into plain-language scenarios that the completed agents (Web App Automation, Salesforce Automation, etc.) can execute to generate framework artifacts.

**Current Capability:**
- Reads test plan specifications
- Sets up page via `generator_setup_page`
- Executes each step and verification live using Playwright tools
- Reads generator log and writes test files with `generator_write_test`
- Currently generates TypeScript Playwright tests (`.spec.ts`) with `test.describe` blocks

**Roadmap:**
- Output plain-language scenario descriptions formatted for completed agents instead of raw `.spec.ts`
- Integration with Playwright Test Planner output (plan → scenario descriptions pipeline)
- Auto-select the correct completed agent based on scenario type (UI → Web App, Salesforce → Salesforce, API → API Automation)
- Batch translation of multiple plan items into agent-ready scenarios
- Support data-driven scenario generation from plan's Examples tables

---

### Test Debug Agent

**File:** `.github/agents/test-debug-agent.agent.md`
**Tools:** execute, read, edit, search, MCP Playwright

The next step after completed agents generate test artifacts. Runs the generated tests, diagnoses failures, and fixes them.

**Current Capability:**
- Reads test file and failure output
- Classifies failure as locator issue or flow issue
- **Locator fix:** Generates page source via Playwright, updates Page JSON, regenerates POM
- **Flow fix:** Modifies test logic, adds graceful handling (if/else for unexpected elements)
- Re-runs tests until passing
- Supports both BDD step definitions and pytest test classes

**Roadmap:**
- Structured root-cause-analysis reporting (categorize: locator drift, timing, data, env)
- Auto-detect Salesforce DOM changes (Lightning component version updates)
- Smart retry logic (distinguish transient failures from genuine bugs)
- Support parallel debugging of multiple failing tests
- Generate fix summaries for PR descriptions
- CI/CD integration for post-deployment test stabilization

---

### Playwright Test Healer

**File:** `.github/agents/playwright-test-healer.agent.md`
**Tools:** Playwright MCP (snapshot, evaluate, console, network), `test_run`, `test_debug`, `test_list`, `browser_generate_locator`, edit
**Model:** Claude Sonnet 4

Variant of the Test Debug Agent, specialized for TypeScript/Playwright `.spec.ts` tests (outside the collab framework). Same debug-and-fix philosophy applied to raw Playwright test suites.

**Current Capability:**
- Runs all tests via `test_run` to identify failures
- Debugs each failing test with `test_debug` (pauses on error)
- Investigates via snapshots, console messages, network requests, DOM evaluation
- Root cause analysis: stale selectors, timing issues, assertion mismatches, app changes
- Edits test code to fix issues (updated selectors, improved waits, corrected assertions)
- Re-runs until green; marks persistent failures as `test.fixme()` with explanation

**Roadmap:**
- Converge with Test Debug Agent into a unified healing agent supporting both pytest and Playwright TS
- Auto-update Page JSONs and regenerate POM when locators drift (for collab framework tests)
- Historical failure tracking (detect flaky vs genuinely broken tests)
- Self-healing locator strategies (fallback selectors, fuzzy matching)
- CI/CD integration for automated nightly healing runs
