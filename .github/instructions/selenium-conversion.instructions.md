# Selenium to Playwright Conversion Reference

## Locator Conversion

Convert all Java `By.*` locators to xpath for Page JSON output.

| Java Locator | XPath Output |
|---|---|
| `By.xpath("//div[@id='x']")` | `//div[@id='x']` (keep as-is) |
| `By.id("myId")` | `//*[@id='myId']` |
| `By.name("myName")` | `//*[@name='myName']` |
| `By.className("myClass")` | `//*[contains(@class,'myClass')]` |
| `By.tagName("input")` | `//input` |
| `By.linkText("Click here")` | `//a[text()='Click here']` |
| `By.partialLinkText("Click")` | `//a[contains(text(),'Click')]` |
| `By.cssSelector("#myId")` | `//*[@id='myId']` |
| `By.cssSelector(".myClass")` | `//*[contains(@class,'myClass')]` |
| `By.cssSelector("input[name='x']")` | `//input[@name='x']` |
| `By.cssSelector("div.cls")` | `//div[contains(@class,'cls')]` |

For complex CSS selectors (pseudo-classes, combinators), add a review comment:
```json
{
  "locatorIdentifierValue": "//div[@class='container']",
  "_review": "Converted from CSS: div.container > span:first-child -- verify manually"
}
```
Remove the `_review` field before final save. It is only a working note.

---

## Element Type Inference

Determine element type from how the locator is **used** in Java code, not from the HTML tag.

| Java Usage Pattern | elementType | Prefix | elementActionMethods |
|---|---|---|---|
| `element.sendKeys("text")` | TextBox | `tb_` | setText,getValue,clearText |
| `element.sendKeys(Keys.ENTER)` | TextBox | `tb_` | setText,getValue,clearText |
| `element.clear()` then `sendKeys` | TextBox | `tb_` | setText,getValue,clearText |
| `element.click()` on button/submit | Button | `btn_` | click |
| `element.click()` on `<a>` / link | Link | `link_` | click,getText |
| `element.getText()` on heading/label | Label | `lb_` | getText |
| `element.getText()` on `<div>` | Div | `div_` | getText |
| `new Select(element).selectByVisibleText()` | DropDown | `dd_` | selectByText,selectByValue,selectByIndex,getSelectedValue,getSelectedText |
| `new Select(element).selectByValue()` | DropDown | `dd_` | selectByText,selectByValue,selectByIndex,getSelectedValue,getSelectedText |
| `new Select(element).selectByIndex()` | DropDown | `dd_` | selectByText,selectByValue,selectByIndex,getSelectedValue,getSelectedText |
| `element.isSelected()` on checkbox | CheckBox | `chk_` | check,unCheck,isChecked |
| `element.isSelected()` on radio | RadioButton | `rb_` | selectRadioButton,isRadioButtonSelected |
| `element.isDisplayed()` | (same as inferred type) | (same) | (add verifyIsElementPresent to verification) |
| `element.getAttribute("value")` | (same as inferred type) | (same) | (add getAttribute to actions) |

**Ambiguous cases:**
- If a locator is used with BOTH `click()` and `getText()`, and it targets `<a>`, use `Link`.
- If a locator is used with BOTH `click()` and `getText()`, and it targets `<button>`, use `Button`.
- If usage is unclear, default to `Div` with `click,getText`.

---

## Element Name Convention

Convert Java field names to collab naming format: `{prefix}_{snake_case_name}`

| Java Field | elementName |
|---|---|
| `inputEmail` | `tb_email` |
| `btnSignIn` | `btn_sign_in` |
| `linkForgotPassword` | `link_forgot_password` |
| `dropdownCountry` | `dd_country` |
| `checkboxRememberMe` | `chk_remember_me` |
| `labelPageTitle` | `lb_page_title` |
| `buttonSubmit` | `btn_submit` |

Rules:
- Strip common prefixes from Java names: `input`, `btn`, `button`, `link`, `lbl`, `label`, `txt`, `chk`, `checkbox`, `dd`, `dropdown`, `select`
- Convert remaining camelCase to snake_case
- Prepend the correct prefix from the element type table

---

## Test Method Conversion

| Java (TestNG) | Python (pytest) |
|---|---|
| `@Test public void testLogin()` | `def test_login(self, page, prop):` |
| `@Test(priority = 1)` | Order methods by priority (top = lowest number) |
| `@Test(description = "...")` | Docstring: `"""..."""` |
| `@Test(enabled = false)` | `@pytest.mark.skip` |
| `@Test(groups = {"smoke"})` | `@pytest.mark.smoke` |
| `@BeforeMethod` | Fixture in conftest.py with `yield` |
| `@AfterMethod` | Fixture teardown (after `yield`) |
| `@BeforeClass` | `@pytest.fixture(scope="class")` |
| `@DataProvider` + `@Test(dataProvider)` | `@pytest.mark.parametrize("param1,param2", [...])` |

### DataProvider Conversion Example

Java:
```java
@DataProvider(name = "loginData")
public Object[][] loginData() {
    return new Object[][] {
        {"user1@test.com", "pass1"},
        {"user2@test.com", "pass2"},
    };
}

@Test(dataProvider = "loginData")
public void testLogin(String email, String password) { ... }
```

Python:
```python
@pytest.mark.parametrize("email,password", [
    ("user1@test.com", "pass1"),
    ("user2@test.com", "pass2"),
])
def test_login(self, page, prop, email, password):
    ...
```

---

## Assertion Conversion

| Java | Python |
|---|---|
| `Assert.assertEquals(actual, expected)` | `assert actual == expected` |
| `Assert.assertNotEquals(actual, expected)` | `assert actual != expected` |
| `Assert.assertTrue(condition)` | `assert condition` |
| `Assert.assertFalse(condition)` | `assert not condition` |
| `Assert.assertNull(obj)` | `assert obj is None` |
| `Assert.assertNotNull(obj)` | `assert obj is not None` |
| `Assert.assertEquals(actual, expected, "msg")` | `assert actual == expected, "msg"` |
| `Assert.fail("msg")` | `pytest.fail("msg")` |
| `softAssert.assertEquals(a, b)` | Collect with `pytest.assume(a == b)` or plain `assert` |
| `softAssert.assertAll()` | (remove -- pytest.assume handles this) |

---

## Selenium Action to Playwright/POM Mapping

| Java Selenium Code | Python POM Method |
|---|---|
| `element.sendKeys("text")` | `page_obj.input_text_tb_<name>("text")` |
| `element.click()` (button) | `page_obj.click_btn_<name>()` |
| `element.click()` (link) | `page_obj.click_link_<name>()` |
| `element.getText()` (label) | `page_obj.get_text_lb_<name>()` |
| `element.getText()` (div) | `page_obj.get_text_div_<name>()` |
| `element.getAttribute("x")` | `page_obj.get_attribute_<prefix>_<name>("x")` |
| `element.clear()` | `page_obj.clear_value_tb_<name>()` |
| `element.isDisplayed()` | `page_obj.is_present_<prefix>_<name>()` |
| `element.isSelected()` (checkbox) | `page_obj.is_option_selected_chk_<name>()` |
| `new Select(el).selectByVisibleText("x")` | `page_obj.drop_down_select_item_by_text_dd_<name>("x")` |
| `new Select(el).selectByValue("x")` | `page_obj.drop_down_select_item_by_value_dd_<name>("x")` |
| `new Select(el).selectByIndex(n)` | `page_obj.drop_down_select_item_by_index_dd_<name>(n)` |
| `new Select(el).getFirstSelectedOption().getText()` | `page_obj.drop_down_get_selected_text_dd_<name>()` |
| `new Select(el).getFirstSelectedOption().getAttribute("value")` | `page_obj.drop_down_get_selected_value_dd_<name>()` |
| `checkbox.click()` (to check) | `page_obj.select_option_chk_<name>()` |
| `checkbox.click()` (to uncheck) | `page_obj.deselect_option_chk_<name>()` |

---

## Navigation and Wait Conversion

| Java Selenium | Python Playwright |
|---|---|
| `driver.get(url)` | `page.goto(url)` then `page.wait_for_load_state('domcontentloaded')` |
| `driver.navigate().to(url)` | `page.goto(url)` |
| `driver.navigate().back()` | `page.go_back()` |
| `driver.navigate().forward()` | `page.go_forward()` |
| `driver.navigate().refresh()` | `page.reload()` |
| `driver.getTitle()` | `page.title()` |
| `driver.getCurrentUrl()` | `page.url` |
| `Thread.sleep(3000)` | `page.wait_for_timeout(3000)` + `# TODO: replace with proper wait` |
| `WebDriverWait(driver, 10).until(EC.visibilityOf(el))` | Remove -- Playwright auto-waits |
| `WebDriverWait(driver, 10).until(EC.elementToBeClickable(el))` | Remove -- Playwright auto-waits |
| `WebDriverWait(driver, 10).until(EC.urlContains("path"))` | `page.wait_for_url("**/path/**")` |
| `WebDriverWait(driver, 10).until(EC.titleIs("Title"))` | `page.wait_for_function("() => document.title === 'Title'")` |

---

## Page JSON Output Template

For each Java Page Object class, generate this structure:

```json
{
  "pageName": "<JavaClassName>",
  "operation": "create",
  "parentClassName": "NA",
  "childClassNames": "NA",
  "locators": [
    {
      "elementName": "<prefix>_<snake_case_name>",
      "elementType": "<Type>",
      "locatorIdentifierType": "xpath",
      "locatorIdentifierValue": "<converted_xpath>",
      "elementActionMethods": "<valid_methods>",
      "elementVerificationMethods": "",
      "locatorChain": "first",
      "isDynamic": false,
      "dynamicParameter": ""
    }
  ]
}
```

Required: ALL 5 top-level keys. ALL 9 locator keys per element. See `page-json-format.instructions.md` for valid types and methods.

---

## Test File Output Template

```python
import pytest
from collab.core.utils.logger_factory import LoggerFactory
from projects.<project>.pageobjects.pw_pages.<PageName> import <PageName>

logger = LoggerFactory.get_logger("TEST")


class Test<ClassName>:
    """Converted from Java: <original_java_class>"""

    def test_<method_name>(self, page, prop):
        """<original @Test description if any>"""
        page_obj = <PageName>(page)

        # Navigation
        page.goto("<url>")
        page.wait_for_load_state('domcontentloaded')

        # Actions
        page_obj.input_text_tb_email("user@test.com")
        page_obj.click_btn_sign_in()

        # Assertions
        assert page.title() == "Dashboard"
```

---

## Reporting Conversion

### Allure Annotation Mapping

| Java Allure | Python pytest |
|---|---|
| `@Epic("Regression Test CRM")` | `@pytest.mark.regression` (custom marker in pytest.ini) |
| `@Feature("Sign In Test")` | Docstring on test class or `@pytest.mark.sign_in` |
| `@Story("Login with valid creds")` | Docstring on test method |
| `@Step("Enter email")` | `logger.info("Step: Enter email")` |
| `@Description("...")` | Docstring: `"""..."""` |
| `@Severity(SeverityLevel.CRITICAL)` | `@pytest.mark.critical` |
| `@Severity(SeverityLevel.NORMAL)` | `@pytest.mark.regression` |
| `@Severity(SeverityLevel.MINOR)` | (no marker needed) |

When `@Epic` or `@Feature` values are found, add matching markers to `pytest.ini`:
```ini
markers =
    regression: Regression tests
    smoke: Smoke tests
    critical: Critical priority tests
    sign_in: Sign in feature tests
```

### Logging Conversion

| Java | Python |
|---|---|
| `LogUtils.info("msg")` | `logger.info("msg")` |
| `LogUtils.error("msg")` | `logger.error("msg")` |
| `LogUtils.warn("msg")` | `logger.warning("msg")` |
| `LogUtils.pass("msg")` | `logger.info("PASS: msg")` |
| `LogUtils.fail("msg")` | `logger.error("FAIL: msg")` |
| `WebUI.logConsole("msg")` | `logger.info("msg")` |

Logger is initialized at module level:
```python
from collab.core.utils.logger_factory import LoggerFactory
logger = LoggerFactory.get_logger("TEST")
```

### Screenshot Configuration

Update `config.ini` `[screenshots]` section based on Java `config.properties`:

| Java config.properties | Python config.ini |
|---|---|
| `SCREENSHOT_PASSED_STEPS=yes` | `test.screenshot.capture = all` |
| `SCREENSHOT_FAILED_STEPS=yes` | `test.screenshot.capture = failed` |
| `SCREENSHOT_ALL_STEPS=yes` | `test.screenshot.capture = all` |
| (no screenshot config) | `test.screenshot.capture = failed` (default) |

Target `config.ini` section:
```ini
[screenshots]
test.screenshot.capture = failed
test.screenshot.directory = reports/screenshots/
test.screenshot.appendtimestring = true
```

### Report Output Commands

After conversion, the user can run tests with different report formats:

```powershell
# HTML report (pytest-html)
pytest tests/ -v --html=reports/report.html --self-contained-html

# Allure report (allure-pytest)
pytest tests/ -v --alluredir=reports/allure
allure serve reports/allure

# JUnit XML (CI/CD integration)
pytest tests/ -v --junitxml=reports/junit.xml

# ReportPortal (requires rp_* config in pytest.ini)
pytest tests/ -v --reportportal
```

### TestNG Listener and Retry Conversion

| Java (TestNG) | Python (pytest) |
|---|---|
| `IRetryAnalyzer` (retry failed tests) | `pytest --reruns 2` (requires `pytest-rerunfailures`) |
| `ITestListener.onTestFailure` | `pytest_runtest_makereport` hook in conftest.py |
| `ITestListener.onTestStart` | `logger.info()` at start of test method |
| `ITestListener.onTestSuccess` | Screenshot fixture (autouse) checks pass status |
| `AnnotationTransformer` (apply retry to all) | `addopts = --reruns 2` in pytest.ini |

---

## Conversion Checklist

Before completing conversion, verify:

- [ ] All Java `By.*` locators converted to xpath
- [ ] All element types correctly inferred from usage
- [ ] All elementNames use correct prefix + snake_case
- [ ] All elementActionMethods are valid for the element type
- [ ] Page JSON has all 5 top-level keys and 9 keys per locator
- [ ] Page JSON validates with `auto_pom_generator_playwright.py validate`
- [ ] POM classes generated with `auto_pom_generator_playwright.py write`
- [ ] Test methods converted to `test_<snake_case>` format
- [ ] All assertions converted correctly
- [ ] `@DataProvider` converted to `@pytest.mark.parametrize`
- [ ] `Thread.sleep()` calls flagged with review comments
- [ ] CSS-to-XPath conversions flagged if complex
- [ ] Test class uses `page` and `prop` fixtures
- [ ] Allure `@Epic`/`@Feature`/`@Severity` mapped to pytest markers
- [ ] Markers added to `pytest.ini`
- [ ] `config.ini` screenshot settings updated
- [ ] Report commands documented for user
