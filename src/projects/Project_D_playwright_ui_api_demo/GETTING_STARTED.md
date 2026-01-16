# Getting Started - Playwright UI + API Demo

## 🎯 What This Project Demonstrates

This project showcases **both Playwright UI automation and API testing** working together, demonstrating:

1. ✅ **Pure API Testing** - Using Playwright's APIRequestContext
2. ✅ **Pure UI Testing** - Using Playwright Page objects
3. ✅ **UI + API Integration** - Combined workflows (KEY FEATURE)
4. ✅ **Client Pattern** - Similar to existing framework patterns

## 📁 Project Structure

```
Project_D_playwright_ui_api_demo/
├── api_objects/              # API path objects
│   ├── client.py            # Playwright API client
│   ├── users.py             # Users API endpoints
│   └── posts.py             # Posts API endpoints
├── configuration/           # Config files
│   ├── common/
│   │   ├── config.ini
│   │   └── logger.ini
│   └── environments/
│       └── qa.ini           # API/UI URLs
├── tests/                   # Test files
│   ├── conftest.py          # Shared fixtures
│   ├── test_api_only.py     # 8 API tests
│   ├── test_ui_only.py      # 6 UI tests
│   ├── test_ui_api_integration.py  # 7 integration tests ⭐
│   └── test_api_with_client.py     # 6 client pattern tests
└── README.md                # Full documentation
```

## 🚀 Quick Start

### Step 1: Set PYTHONPATH

**Windows PowerShell:**
```powershell
$env:PYTHONPATH="C:\Users\PawanKumarSingh\hcsc\crouwdsource-tool\cs-coreframework-python\src"
```

**Linux/Mac:**
```bash
export PYTHONPATH=/path/to/cs-coreframework-python/src
```

### Step 2: Navigate to Project

```bash
cd cs-coreframework-python/src/projects/Project_D_playwright_ui_api_demo
```

### Step 3: Run Tests

```bash
# Run all tests
python -m pytest tests/ -v

# Run integration tests (KEY DEMO)
python -m pytest tests/test_ui_api_integration.py -v -s

# Run specific test
python -m pytest tests/test_api_only.py::TestPlaywrightAPIOnly::test_get_all_users -v
```

## 📝 Test Files Explained

### 1. `test_api_only.py` - Pure API Tests

Demonstrates Playwright API capabilities:
- GET requests with query parameters
- POST requests with JSON body
- PUT/PATCH/DELETE operations
- Response validation
- JSONPath queries

**Example:**
```python
def test_get_all_users(self, playwright_api_client, prop):
    api_url = prop.environment.get("urls", "test.api.users")
    response = playwright_api_client.get(api_url)
    response.is_status_code(200)
    users = response.get_json()
    assert len(users) > 0
```

### 2. `test_ui_only.py` - Pure UI Tests

Demonstrates Playwright UI automation:
- Page navigation
- Form interactions
- Element verification
- Screenshots

**Example:**
```python
def test_form_interaction(self, page, prop):
    base_page = BasePagePlaywright(page)
    base_page.open_url(login_url)
    base_page.do.input_text("id|username", "tomsmith")
    base_page.do.click("css_selector|button[type='submit']")
```

### 3. `test_ui_api_integration.py` ⭐ **KEY DEMO**

Shows UI and API working together:
- API setup → UI verification
- UI action → API verification
- Shared authentication
- Data-driven testing
- Parallel verification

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

**Example:**
```python
def test_get_user_via_client(self, api_client):
    response = api_client.users.get_user_by_id(1)
    response.is_status_code(200)
    user = response.get_json()
```

## 🎭 Key Integration Patterns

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

# Verify backend via API
response = api_client.get_user(new_id)
assert response.json()["name"] == "Test User"
```

### Pattern 3: Shared Authentication
```python
# Login via API
token = api_client.login(credentials)

# Use same session in UI
page.context.add_cookies(api_client.get_cookies())
page.goto("/dashboard")  # Already authenticated
```

## 🔧 Configuration

### Environment URLs

Edit `configuration/environments/qa.ini`:
```ini
[urls]
test.baseURI1.homepage = https://the-internet.herokuapp.com
test.api.users = https://jsonplaceholder.typicode.com/users
test.api.posts = https://jsonplaceholder.typicode.com/posts
```

### Browser Settings

Edit `configuration/common/config.ini`:
```ini
[browser]
test.playwright.browser = chromium
test.playwright.headless = false  # Set true for headless
```

## 📊 Test Results

After running tests, check:
- **Screenshots**: `reports/screenshots/`
- **Logs**: `reports/logs/test.log`
- **Console**: Test output with `-v` flag

## 🐛 Troubleshooting

### ModuleNotFoundError
**Solution:** Set PYTHONPATH correctly
```bash
export PYTHONPATH=/path/to/cs-coreframework-python/src
```

### Playwright browser not found
**Solution:** Install browsers
```bash
python -m playwright install chromium
```

### Tests timeout
**Solution:** Check internet connection (tests use public APIs)

## 📚 Documentation

- **README.md** - Comprehensive guide with all features
- **QUICKSTART.md** - Quick start instructions
- **PROJECT_SUMMARY.md** - Project overview
- **Code Comments** - Detailed docstrings in all files

## 🎯 What to Try First

1. **Start Simple**: Run `test_api_only.py` to see API testing
2. **Try UI**: Run `test_ui_only.py` to see UI automation
3. **See Integration**: Run `test_ui_api_integration.py` to see them together ⭐
4. **Client Pattern**: Run `test_api_with_client.py` to see client usage

## 💡 Tips

- Use `-s` flag to see print statements: `pytest tests/ -v -s`
- Use `-k` to filter tests: `pytest -k "api" -v`
- Check screenshots in `reports/screenshots/` after UI tests
- Review logs in `reports/logs/test.log` for debugging

---

**Ready to explore Playwright UI + API integration!** 🚀

Run `python -m pytest tests/test_ui_api_integration.py -v -s` to see the magic!
