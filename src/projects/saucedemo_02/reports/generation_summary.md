# UI Test Generation Summary

**URL:** https://www.saucedemo.com
**Project:** src/projects/saucedemo_02
**Generated:** 2026-02-25

## Pages Captured

| Page | Page JSON | POM Class | Locators |
|------|-----------|-----------|----------|
| LoginPage | `LoginPage.json` | `LoginPage.py` | 3 |
| ProductsPage | `ProductsPage.json` | `ProductsPage.py` | 6 |
| CartPage | `CartPage.json` | `CartPage.py` | 6 |

## Tests

| File | Class | Test Methods |
|------|-------|-------------|
| `test_cart.py` | `TestCart` | `test_cart_remove_and_continue_shopping` |

## Test Scenario Coverage

| Step | Action | Page Object |
|------|--------|-------------|
| 1 | Login with credentials | LoginPage |
| 2 | Add Backpack ($29.99) | ProductsPage |
| 3 | Add Bike Light ($9.99) | ProductsPage |
| 4 | Add T-Shirt ($15.99) | ProductsPage |
| 5 | Go to cart | ProductsPage |
| 6 | Remove Bike Light | CartPage |
| 7 | Verify 2 items in cart | CartPage |
| 8 | Verify total = $45.98 | CartPage |
| 9 | Continue shopping | CartPage |
| 10 | Add Fleece Jacket ($49.99) | ProductsPage |
| 11 | Go to cart | ProductsPage |
| 12 | Verify 3 items, total = $95.97 | CartPage |

## Files Generated

- `pagejsons_playwright/LoginPage.json`
- `pagejsons_playwright/ProductsPage.json`
- `pagejsons_playwright/CartPage.json`
- `pageobjects/pw_pages/LoginPage.py`
- `pageobjects/pw_pages/ProductsPage.py`
- `pageobjects/pw_pages/CartPage.py`
- `tests/test_cart.py`
- `tests/conftest.py`
- `conftest.py`

## Validation

- Artifact validator: PASSED
- POM generation: PASSED (3 POM classes)
- Page JSON validation: PASSED (3 JSONs)

## Run Commands

```
pytest tests/ -v --html=reports/report.html --self-contained-html
pytest tests/ -v --junitxml=reports/junit.xml
```
