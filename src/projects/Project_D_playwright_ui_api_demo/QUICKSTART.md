# Quick Start Guide - Playwright UI + API Demo

## Prerequisites

1. **Python 3.11+** installed
2. **Dependencies** installed:
   ```bash
   cd cs-coreframework-python
   pip install -r requirements_core.txt
   python -m playwright install chromium
   ```

## Setup

### 1. Set PYTHONPATH

**Windows PowerShell:**
```powershell
$env:PYTHONPATH="C:\Users\PawanKumarSingh\hcsc\crouwdsource-tool\cs-coreframework-python\src"
```

**Linux/Mac:**
```bash
export PYTHONPATH=/path/to/cs-coreframework-python/src
```

### 2. Navigate to Project

```bash
cd cs-coreframework-python/src/projects/Project_D_playwright_ui_api_demo
```

## Running Tests

### Run All Tests

```bash
python -m pytest tests/ -v
```

### Run Specific Test Suites

```bash
# API only tests
python -m pytest tests/test_api_only.py -v

# UI only tests  
python -m pytest tests/test_ui_only.py -v

# Integration tests (KEY DEMO)
python -m pytest tests/test_ui_api_integration.py -v

# Client pattern tests
python -m pytest tests/test_api_with_client.py -v
```

### Run Single Test

```bash
python -m pytest tests/test_ui_api_integration.py::TestPlaywrightUIIntegration::test_comprehensive_workflow -v
```

## Test Examples

### Example 1: Pure API Test

```python
def test_get_users(playwright_api_client, prop):
    api_url = prop.environment.get("urls", "test.api.users")
    response = playwright_api_client.get(api_url)
    response.is_status_code(200)
    users = response.get_json()
    assert len(users) > 0
```

### Example 2: Pure UI Test

```python
def test_navigate(page, prop):
    base_page = BasePagePlaywright(page)
    base_page.open_url(prop.environment.get("urls", "test.baseURI1.homepage"))
    assert "The Internet" in base_page.get_title()
```

### Example 3: UI + API Integration

```python
def test_api_setup_ui_verify(playwright_api_client, page, prop):
    # Get data via API
    response = playwright_api_client.get(api_url)
    user_data = response.get_json()
    
    # Verify in UI
    base_page = BasePagePlaywright(page)
    base_page.open_url(base_url)
    # Verify UI shows correct data
```

## Project Structure

```
Project_D_playwright_ui_api_demo/
├── api_objects/          # API path objects
├── configuration/        # Config files
├── tests/               # Test files
│   ├── test_api_only.py
│   ├── test_ui_only.py
│   ├── test_ui_api_integration.py  # KEY DEMO
│   └── test_api_with_client.py
└── README.md           # Full documentation
```

## Key Features Demonstrated

✅ Pure Playwright API testing
✅ Pure Playwright UI automation  
✅ UI + API integration
✅ Shared authentication
✅ Client pattern usage
✅ Comprehensive workflows

## Troubleshooting

**Issue:** `ModuleNotFoundError: No module named 'collab'`
- **Fix:** Set PYTHONPATH to `cs-coreframework-python/src`

**Issue:** `Playwright browser not found`
- **Fix:** Run `python -m playwright install chromium`

**Issue:** Tests timeout
- **Fix:** Check internet connection (tests use public APIs)

## Next Steps

1. Review test files to understand patterns
2. Check `README.md` for detailed documentation
3. Modify tests to match your use case
4. Extend with your own API/UI tests

---

**Ready to test!** Run `python -m pytest tests/ -v` to see all demos in action.
