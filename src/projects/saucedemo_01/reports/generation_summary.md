# UI Test Generation Summary

**URL:** https://www.saucedemo.com
**Project:** src/projects/saucedemo_01
**Generated:** 2026-02-25

## Pages Captured

| Page | Page JSON | POM Class | Locators |
|------|-----------|-----------|----------|
| LoginPage | `LoginPage.json` | `LoginPage.py` | 3 |
| ProductsPage | `ProductsPage.json` | `ProductsPage.py` | 11 |
| CartPage | `CartPage.json` | `CartPage.py` | 11 |

## Tests

| File | Class | Test Methods |
|------|-------|-------------|
| `test_cart.py` | `TestCart` | `test_cart_add_remove_and_verify_totals` |

## Files Generated

- `pagejsons_playwright/LoginPage.json`
- `pagejsons_playwright/ProductsPage.json`
- `pagejsons_playwright/CartPage.json`
- `pageobjects/pw_pages/LoginPage.py`
- `pageobjects/pw_pages/ProductsPage.py`
- `pageobjects/pw_pages/CartPage.py`
- `tests/test_cart.py`
- `tests/conftest.py`
- `configuration/common/config.ini`
- `configuration/environments/qa.ini`

## Validation

- Artifact validator: PASSED
- POM generation: PASSED

## Run Commands

```
pytest tests/ -v --html=reports/report.html --self-contained-html
pytest tests/ -v --junitxml=reports/junit.xml
```
