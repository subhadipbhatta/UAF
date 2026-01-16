# Project D: Playwright UI + API Demo

This project demonstrates comprehensive Playwright capabilities including both UI automation and API testing, showing how they work together seamlessly.

## Overview

This demo project showcases:
- ✅ **Pure Playwright API Testing** - API-only tests using Playwright's APIRequestContext
- ✅ **Pure Playwright UI Testing** - UI automation tests using Playwright Page objects
- ✅ **UI + API Integration** - Tests that combine both UI and API testing
- ✅ **Client Pattern** - Using path objects similar to existing framework patterns
- ✅ **Shared Authentication** - Demonstrating auth state sharing between UI and API
- ✅ **Comprehensive Workflows** - End-to-end tests using both tools

## Project Structure

```
Project_D_playwright_ui_api_demo/
├── api_objects/              # API path objects using Playwright API
│   ├── client.py            # Playwright API client
│   ├── users.py             # Users API endpoints
│   └── posts.py             # Posts API endpoints
├── configuration/           # Configuration files
│   ├── common/
│   │   ├── config.ini      # Common configuration
│   │   └── logger.ini      # Logger configuration
│   └── environments/
│       └── qa.ini          # Environment URLs
├── tests/                   # Test files
│   ├── conftest.py         # Shared fixtures (UI + API)
│   ├── test_api_only.py    # Pure API tests
│   ├── test_ui_only.py     # Pure UI tests
│   ├── test_ui_api_integration.py  # UI + API integration tests
│   └── test_api_with_client.py     # API tests using client pattern
└── pytest.ini              # Pytest configuration
```

## Test Files

### 1. `test_api_only.py` - Pure API Testing

Demonstrates Playwright API capabilities:
- GET requests with query parameters
- POST requests with JSON body
- PUT/PATCH requests for updates
- DELETE requests
- Response validation (status codes, headers, JSON)
- JSONPath validation
- Custom headers

**Example:**
```python
def test_get_all_users(self, playwright_api_client, prop):
    api_url = prop.environment.get("urls", "test.api.users")
    response = playwright_api_client.get(api_url)
    response.is_status_code(200)
    users = response.get_json()
    assert len(users) > 0
```

### 2. `test_ui_only.py` - Pure UI Testing

Demonstrates Playwright UI automation:
- Page navigation
- Form interactions
- Checkbox handling
- Dynamic content waiting
- Screenshots
- Element verification

**Example:**
```python
def test_form_interaction(self, page, prop):
    base_page = BasePagePlaywright(page)
    base_page.open_url(login_url)
    base_page.do.input_text("id|username", "tomsmith")
    base_page.do.click("css_selector|button[type='submit']")
```

### 3. `test_ui_api_integration.py` - Integration Tests ⭐

**KEY DEMO** - Shows UI and API working together:
- API setup → UI verification
- UI action → API verification
- Shared authentication between UI and API
- API data-driven UI tests
- Parallel verification (UI + API)
- Error handling with fallback
- Comprehensive workflows

**Example:**
```python
def test_api_setup_then_ui_verification(self, playwright_api_client, page, prop):
    # Step 1: Get data via API
    response = playwright_api_client.get(api_url)
    user_data = response.get_json()
    
    # Step 2: Verify in UI
    base_page = BasePagePlaywright(page)
    base_page.open_url(base_url)
    # Verify UI shows correct data
```

### 4. `test_api_with_client.py` - Client Pattern

Demonstrates using API client pattern:
- Path objects (Users, Posts)
- Request kwargs management
- History tracking
- Similar to existing framework patterns

**Example:**
```python
def test_get_user_via_client(self, api_client):
    response = api_client.users.get_user_by_id(1)
    response.is_status_code(200)
    user = response.get_json()
```

## Running Tests

### Prerequisites

1. Install dependencies:
```bash
cd cs-coreframework-python
pip install -r requirements_core.txt
python -m playwright install chromium
```

2. Set PYTHONPATH:
```bash
# Windows PowerShell
$env:PYTHONPATH="C:\Users\PawanKumarSingh\hcsc\crouwdsource-tool\cs-coreframework-python\src"

# Linux/Mac
export PYTHONPATH=/path/to/cs-coreframework-python/src
```

### Run All Tests

```bash
cd cs-coreframework-python/src/projects/Project_D_playwright_ui_api_demo
python -m pytest tests/ -v
```

### Run Specific Test Files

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

### Run Specific Test

```bash
python -m pytest tests/test_ui_api_integration.py::TestPlaywrightUIIntegration::test_comprehensive_workflow -v
```

## Key Features Demonstrated

### 1. Unified Testing Tool
- Same Playwright library for UI and API
- Shared context and authentication
- Consistent API across both modes

### 2. Integration Scenarios

#### API Setup → UI Verification
```python
# Get data via API
user = api_client.get_user(1)

# Verify in UI
page.goto(f"/users/{user['id']}")
assert page.text_content("h1") == user['name']
```

#### UI Action → API Verification
```python
# Perform action in UI
page.click("button#create-user")
page.fill("input#name", "New User")

# Verify via API
response = api_client.get_user(new_user_id)
assert response.json()["name"] == "New User"
```

#### Shared Authentication
```python
# Login via API
token = api_client.login(username, password)

# Use same auth in UI
page.context.add_cookies(api_client.get_cookies())
page.goto("/protected-page")
```

### 3. Client Pattern

Similar to existing framework:
```python
# Setup client
api_client = PlaywrightAPIClient(...)

# Use path objects
response = api_client.users.get_all_users()
response = api_client.posts.create_post(data)
```

## Test Data Sources

This demo uses public APIs:
- **JSONPlaceholder** (https://jsonplaceholder.typicode.com) - REST API for testing
- **The Internet** (https://the-internet.herokuapp.com) - UI testing playground
- **httpbin.org** - HTTP testing service

## Configuration

### Environment URLs

Edit `configuration/environments/qa.ini`:
```ini
[urls]
test.baseURI1.homepage = https://the-internet.herokuapp.com
test.baseURI2.api = https://httpbin.org
test.api.users = https://jsonplaceholder.typicode.com/users
test.api.posts = https://jsonplaceholder.typicode.com/posts
```

### Browser Settings

Edit `configuration/common/config.ini`:
```ini
[browser]
test.playwright.browser = chromium
test.playwright.headless = false  # Set to true for headless mode
```

## Screenshots

Screenshots are automatically captured:
- On test failure: `reports/screenshots/failed/`
- On test success: `reports/screenshots/passed/` (if configured)

## Logs

Test logs are saved to:
- `reports/logs/test.log`

## Best Practices Demonstrated

1. **Separation of Concerns**
   - API tests in `test_api_only.py`
   - UI tests in `test_ui_only.py`
   - Integration tests in `test_ui_api_integration.py`

2. **Reusable Fixtures**
   - Session-level API context (shared across tests)
   - Function-level page objects (fresh for each test)

3. **Error Handling**
   - Try-except blocks for API errors
   - Fallback strategies (API → UI)

4. **Data Management**
   - API as data source
   - Environment variables for configuration

5. **History Tracking**
   - All API requests tracked
   - Debugging support

## Integration Patterns

### Pattern 1: API Setup → UI Test
```python
# Setup test data via API
user = api_client.create_user(data)

# Test UI with that data
page.goto(f"/users/{user['id']}")
assert page.locator("#user-name").text_content() == user['name']
```

### Pattern 2: UI Action → API Verification
```python
# Perform action in UI
page.click("#create-button")
page.fill("#form-name", "Test User")

# Verify backend state via API
response = api_client.get_user(new_id)
assert response.json()["name"] == "Test User"
```

### Pattern 3: Parallel Verification
```python
# Verify via both UI and API
ui_data = page.locator("#data").text_content()
api_data = api_client.get_data().json()["value"]
assert ui_data == api_data
```

### Pattern 4: Shared Authentication
```python
# Login via API
token = api_client.login(credentials)

# Use same session in UI
page.context.add_cookies(api_client.get_cookies())
page.goto("/dashboard")  # Already authenticated
```

## Troubleshooting

### Issue: ModuleNotFoundError

**Solution:** Set PYTHONPATH
```bash
export PYTHONPATH=/path/to/cs-coreframework-python/src
```

### Issue: Playwright browser not found

**Solution:** Install browsers
```bash
python -m playwright install chromium
```

### Issue: API requests timing out

**Solution:** Increase timeout in conftest.py
```python
context_manager.initialize(timeout=60000)  # 60 seconds
```

## Next Steps

1. **Extend API Objects**: Add more path objects (Comments, Albums, etc.)
2. **Add Page Objects**: Create Playwright page objects for UI elements
3. **Custom Fixtures**: Add project-specific fixtures
4. **CI/CD Integration**: Add to CI/CD pipeline
5. **Reporting**: Integrate with reporting tools

## References

- [Playwright API Documentation](../../../collab/restapi/PLAYWRIGHT_API_README.md)
- [Playwright UI Documentation](../../../README.md)
- Framework documentation in root README.md

---

**Happy Testing with Playwright UI + API!** 🎭🚀
