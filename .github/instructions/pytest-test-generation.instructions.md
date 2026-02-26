# Pytest Test File Generation

**Pre-requisite:** POM classes must exist in `pageobjects/pw_pages/` before writing tests. **ALWAYS read the POM `.py` files first** to get exact method names. Never guess.

---

## Method Naming (CRITICAL)

POM methods use **double-prefix** names: `{action}_{type_prefix}_{elementName}`

Since `elementName` in the JSON already includes the prefix (e.g. `tb_username`), the generated method doubles it:

```
JSON elementName: "tb_username"  (TextBox)  →  input_text_tb_tb_username(text)
JSON elementName: "btn_save"     (Button)   →  click_btn_btn_save()
JSON elementName: "lb_stage"     (Label)    →  get_text_lb_lb_stage()
JSON elementName: "cmb_stage"    (ComboBox) →  click_cmb_cmb_stage()
JSON elementName: "mnu_delete"   (MenuItem) →  click_mnu_mnu_delete()
```

Dynamic elements append `_dynamic`: `click_opt_opt_stage_value_dynamic(stage_value)`

Verification methods follow the same pattern: `is_present_btn_btn_save()`, `is_text_lb_lb_stage(text)`

---

## File Template

```python
import pytest
from datetime import datetime, timedelta
from collab.core.utils.logger_factory import LoggerFactory
from projects.<project>.pageobjects.pw_pages.LoginPage import LoginPage
from projects.<project>.pageobjects.pw_pages.SomePage import SomePage

logger = LoggerFactory.get_logger("TEST")


class TestScenarioName:

    def test_scenario_name(self, page, prop):
        logger.info("Step: Login to Salesforce")
        # ... steps using POM methods ...
```

- One file per functional area, one class per file
- Fixtures: `page` (Playwright Page), `prop` (ConfigReader)
- Log every step: `logger.info("Step: ...")`
- Pure pytest only — no BDD, no `.feature`, no `pytest_bdd`

---

## Config & Credentials

Read from `configuration/common/config.ini` — never hardcode:

```python
base_url = prop.common.get("urls", "test.baseURI")
username = prop.common.get("credentials", "username")
password = prop.common.get("credentials", "password")
```

---

## Patterns

### Login (with persistent session check)
```python
page.goto(base_url)
page.wait_for_load_state('domcontentloaded')
if "lightning" not in page.url.lower():
    login = LoginPage(page)
    login.input_text_tb_tb_username(username)
    login.input_text_tb_tb_password(password)
    login.click_btn_btn_login()
    page.wait_for_url("**/lightning/**", timeout=60000)
```

### Navigation (direct URL, never App Launcher)
```python
org_base = page.url.split("/lightning")[0]
page.goto(f"{org_base}/lightning/o/Opportunity/list")
page.wait_for_url("**/Opportunity/**", timeout=30000)
page.wait_for_load_state('domcontentloaded')
```

### Standard ComboBox (Stage, Type)
```python
opp_edit.click_cmb_cmb_stage()
page.wait_for_timeout(500)
opp_edit.click_opt_opt_stage_value_dynamic("Proposal/Price Quote")
```

### Searchable ComboBox (Account Name)
Use `input_text_slow` (character-wise typing via `press_sequentially`) instead of `input_text` (`fill`) so Salesforce triggers its search-as-you-type behaviour.
```python
opp_edit.click_cmb_cmb_account()
opp_edit.input_text_tb_tb_search_account_slow("Edge Communications", delay=100)  # Types character by character
page.wait_for_timeout(1500)
opp_edit.click_opt_opt_account_value_dynamic("Edge Communications")
```

### Delete Flow
```python
detail.click_btn_btn_show_more_actions()
page.wait_for_timeout(1000)
detail.click_mnu_mnu_delete()
page.wait_for_timeout(1000)
detail.click_btn_btn_delete_confirm()
page.wait_for_url("**/Opportunity/**", timeout=30000)
```

### Date (dynamic)
```python
close_date = (datetime.now() + timedelta(days=30)).strftime("%m/%d/%Y")
opp_edit.input_text_tb_tb_close_date(close_date)
```

---

## Wait Rules

- After `goto()` → `page.wait_for_load_state('domcontentloaded')`
- After navigation/save → `page.wait_for_url("**/pattern/**", timeout=30000)`
- Combobox search delay → `page.wait_for_timeout(1500)` (only valid use of timeout)
- **NEVER** use `networkidle`

---

## Working with `locatorChain: "all"` Methods

Locators with `locatorChain: "all"` return a **list** of text values (not a single string). Use them for counting items, summing prices, or verifying collections.

### Count items in a list
```python
cart_items = cart.get_text_div_div_cart_items()
assert len(cart_items) == 3, f"Expected 3 items in cart, but found {len(cart_items)}"
```

### Sum prices from a list
```python
prices = cart.get_text_lb_lb_item_price()
price_values = [float(p.replace("$", "")) for p in prices]
total = sum(price_values)
expected_total = 29.99 + 15.99 + 49.99
assert abs(total - expected_total) < 0.01, f"Expected total ~${expected_total}, but got ${total}"
```

### Verify specific items are present
```python
names = cart.get_text_lb_lb_item_name()
assert "Sauce Labs Backpack" in names, "Backpack not found in cart"
assert "Sauce Labs Bike Light" not in names, "Bike Light should have been removed"
```

**IMPORTANT:** These methods return `list[str]` because the POM must use `locator.all_inner_texts()` for multi-element locators. See `page-json-format.instructions.md` for the mandatory post-generation POM fix.

---

## Don'ts

- Don't guess method names — read the POM `.py` file
- Don't use single-prefix (`click_btn_save`) — it's always double (`click_btn_btn_save`)
- Don't hardcode URLs or credentials — use `prop.common.get(...)`
- Don't use raw `page.locator(xpath)` — use POM methods
- Don't use BDD / `pytest_bdd` — pure pytest only
- Don't call `self.do.get_text()` for `locatorChain: "all"` locators — use `self.locate.get_locator().all_inner_texts()` instead
