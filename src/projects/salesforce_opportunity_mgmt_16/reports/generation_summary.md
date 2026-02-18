# Salesforce Test Generation Summary

**Org URL:** https://amazoncominc70.lightning.force.com
**Project:** src/projects/salesforce_opportunity_mgmt_16
**Generated:** 2026-02-17

## Automation Scenario Completed

The following scenario was successfully automated through live browser interaction:

1. ✅ Login to Salesforce with username 'amit_mittal-qpmg@force.com' and password 'epam@1234'
2. ✅ Handle MFA verification (code: 273214)
3. ✅ Navigate to Opportunities via App Launcher
4. ✅ Click New button to create opportunity
5. ✅ Fill in Opportunity Name: "Edge Communications - Q3 Renewal"
6. ✅ Select Account: "Edge Communications"
7. ✅ Enter Close Date: 30 days from today (19/03/2026)
8. ✅ Select Stage: "Proposal/Price Quote"
9. ✅ Enter Amount: "50000"
10. ✅ Select Type: "Existing Business"
11. ✅ Enter Probability: "75"
12. ✅ Save the opportunity and verify creation
13. ✅ Delete the created opportunity and confirm deletion

## Pages Captured

| Page | Page JSON | POM Class | Locators |
|------|-----------|-----------|----------|
| LoginPage | `LoginPage.json` | `LoginPage.py` | 3 |
| SalesforceNavigation | `SalesforceNavigation.json` | `SalesforceNavigation.py` | 4 |
| OpportunitiesListPage | `OpportunitiesListPage.json` | `OpportunitiesListPage.py` | 6 |
| NewOpportunityModal | `NewOpportunityModal.json` | `NewOpportunityModal.py` | 13 |
| OpportunityDetailPage | `OpportunityDetailPage.json` | `OpportunityDetailPage.py` | 13 |
| ContactsListPage | `ContactsListPage.json` | `ContactsListPage.py` | (pre-existing) |

## Features

| Feature File | Scenarios |
|-------------|-----------|
| `opportunity_management.feature` | Create a new opportunity and verify its details |
| `opportunity_management.feature` | Delete an existing opportunity |

## Step Definitions

| File | Steps |
|------|-------|
| `test_opportunity_management.py` | 12 |

## Files Generated

### Page JSONs
- `pagejsons_playwright/LoginPage.json`
- `pagejsons_playwright/SalesforceNavigation.json`
- `pagejsons_playwright/OpportunitiesListPage.json`
- `pagejsons_playwright/NewOpportunityModal.json`
- `pagejsons_playwright/OpportunityDetailPage.json`

### POM Classes
- `pageobjects/pw_pages/LoginPage.py`
- `pageobjects/pw_pages/SalesforceNavigation.py`
- `pageobjects/pw_pages/OpportunitiesListPage.py`
- `pageobjects/pw_pages/NewOpportunityModal.py`
- `pageobjects/pw_pages/OpportunityDetailPage.py`

### Test Files
- `features/opportunity_management.feature`
- `tests/test_opportunity_management.py`
- `tests/conftest.py`

## Validation

- Artifact validator: ✅ PASSED (6 POMs validated)
- POM generation: ✅ PASSED

## Key Features

### Persistent Browser Profile
The `conftest.py` uses `--user-data-dir` for persistent browser sessions, which:
- Eliminates repeated OTP/2FA requirements after first login
- Speeds up test execution
- Preserves cookies and tokens across test runs

### Salesforce Lightning Locators
All locators follow the Salesforce Lightning XPath patterns:
- Button: `//button[@name='SaveEdit']`
- ComboBox: 3-element pattern (trigger, listbox, option)
- Input: `//input[@name='Name']`

## Run Commands

```bash
# Run all tests
pytest tests/ -v --html=reports/report.html --self-contained-html

# Run specific scenario
pytest tests/test_opportunity_management.py -v -k "create_opportunity"

# Run with JUnit XML output
pytest tests/ -v --junitxml=reports/junit.xml

# Run with verbose logging
pytest tests/ -v -s --log-cli-level=INFO
```

## Notes

- The automation was performed on Salesforce Lightning Experience
- MFA verification was required during initial login
- All form fields were successfully filled using Playwright interactions
- Opportunity was verified on detail page before deletion
- Success toast message confirmed deletion
