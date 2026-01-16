# Playwright API Testing Guide

Comprehensive guide for Playwright API testing capabilities in the framework.

## Table of Contents

1. [Introduction](#introduction)
2. [Quick Start](#quick-start)
3. [Features](#features)
4. [Architecture](#architecture)
5. [Installation](#installation)
6. [Basic Usage](#basic-usage)
7. [Advanced Features](#advanced-features)
8. [Examples](#examples)
9. [Integration with Existing Framework](#integration-with-existing-framework)
10. [Migration Guide](#migration-guide)
11. [API Reference](#api-reference)
12. [Best Practices](#best-practices)
13. [Troubleshooting](#troubleshooting)

## Introduction

The Playwright API testing module provides comprehensive API testing capabilities using Playwright's APIRequestContext. This implementation runs alongside the existing `requests`-based API testing framework without any conflicts.

### Why Playwright API?

- **Unified Testing**: Use the same tool for UI and API testing
- **Shared Authentication**: Share auth state between UI and API tests
- **Network Interception**: Mock and modify requests/responses
- **Better Performance**: Reusable API contexts
- **Modern Features**: Built-in retry, HAR recording, and more

### Requests vs Playwright API

| Feature | Requests Library | Playwright API |
|---------|-----------------|----------------|
| HTTP Methods | ✅ Full support | ✅ Full support |
| Authentication | ✅ Basic/Bearer/Custom | ✅ Basic/Bearer/Custom |
| File Upload | ✅ Multipart | ✅ Multipart |
| Network Mocking | ❌ Requires separate tools | ✅ Built-in |
| Shared UI/API Auth | ❌ Manual | ✅ Automatic |
| Context Reuse | ❌ Manual sessions | ✅ Built-in contexts |
| HAR Recording | ❌ Not available | ✅ Built-in |
| Browser Integration | ❌ Separate | ✅ Seamless |

## Quick Start

### Installation

Ensure Playwright is installed (already in `requirements_core.txt`):

```bash
pip install playwright==1.57.0
python -m playwright install chromium
```

### Basic Example

```python
from collab.restapi.request.playwright_wrapper import PlaywrightAPIWrapper

# Create API client
api_client = PlaywrightAPIWrapper()

# Make a GET request
response = api_client.get("https://api.example.com/users")

# Validate response
response.is_status_code(200)
data = response.get_json()

print(f"Got {len(data)} users")
```

## Features

### Core Features

1. **HTTP Methods**: GET, POST, PUT, DELETE, PATCH, HEAD, OPTIONS
2. **Request Configuration**: Headers, params, data, JSON, files, timeout
3. **Response Validation**: Status codes, headers, content, JSON paths
4. **History Tracking**: Request/response logging and debugging
5. **Authentication**: Bearer tokens, API keys, Basic auth, cookies
6. **File Operations**: Upload/download with multipart support
7. **Network Interception**: Mock responses, modify requests, abort requests
8. **Decorators**: Retry, logging, performance tracking, caching

### Advanced Features

- Storage state management (share cookies with UI tests)
- Request/response interception and mocking
- Automatic retry with exponential backoff
- Performance metrics and timing
- HAR file recording (for debugging)
- Rate limiting and throttling
- Response caching

## Architecture

```
Playwright API Framework
├── Request Layer
│   ├── PlaywrightAPIWrapper (main request handler)
│   ├── PlaywrightAPIContext (context lifecycle manager)
│   ├── PlaywrightRequestKwargs (parameter builder)
│   ├── PlaywrightAuth (authentication helper)
│   ├── PlaywrightFileHandler (file operations)
│   ├── PlaywrightInterceptor (network mocking)
│   └── Decorators (retry, logging, etc.)
├── Response Layer
│   ├── PlaywrightResponseValidator (validation)
│   ├── PlaywrightJSONValidator (JSON specific)
│   ├── PlaywrightCSVValidator (CSV specific)
│   └── PlaywrightHistory (history tracking)
├── Base Layer
│   └── BasePathPlaywright (base class for path objects)
└── Exception Layer
    └── Playwright Exceptions (custom error types)
```

## Installation

### 1. Framework Already Includes Playwright

The framework's `requirements_core.txt` already includes:

```
playwright==1.57.0
```

### 2. Install Playwright Browsers

```bash
# Install Chromium (recommended for API testing)
python -m playwright install chromium

# Or install all browsers
python -m playwright install
```

### 3. Verify Installation

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    context = p.request.new_context()
    response = context.get("https://httpbin.org/get")
    print(f"Status: {response.status}")
    context.dispose()
```

## Basic Usage

### Creating an API Client

#### Option 1: Simple Wrapper (Auto-managed context)

```python
from collab.restapi.request.playwright_wrapper import PlaywrightAPIWrapper

# Create wrapper with auto-managed context
api = PlaywrightAPIWrapper()

# Make requests
response = api.get("https://api.example.com/users")
print(response.get_json())

# Context auto-disposes when object is destroyed
```

#### Option 2: Explicit Context Management

```python
from collab.restapi.request.playwright_wrapper import PlaywrightAPIContext, PlaywrightAPIWrapper

# Create context manager
context_manager = PlaywrightAPIContext()
context = context_manager.initialize(
    base_url="https://api.example.com",
    extra_http_headers={"X-API-Key": "your-key"}
)

# Create wrapper with context
api = PlaywrightAPIWrapper(context_manager=context_manager)

# Make requests
response = api.get("/users")

# Cleanup
context_manager.dispose()
```

#### Option 3: Context Manager Pattern

```python
from collab.restapi.request.playwright_wrapper import PlaywrightAPIContext

with PlaywrightAPIContext() as context_mgr:
    api = PlaywrightAPIWrapper(context_manager=context_mgr)
    response = api.get("https://api.example.com/users")
    print(response.get_json())
# Auto-cleanup on exit
```

### Making Requests

#### GET Request

```python
# Simple GET
response = api.get("https://api.example.com/users")

# GET with query parameters
from collab.restapi.request.playwright_kwargs import PlaywrightRequestKwargs

kwargs = PlaywrightRequestKwargs()
kwargs.add_to_params("page", 1)
kwargs.add_to_params("limit", 10)

response = api.get("https://api.example.com/users", **kwargs.kwargs)
```

#### POST Request with JSON

```python
# Create request parameters
kwargs = PlaywrightRequestKwargs()
kwargs.add_to_json("name", "John Doe")
kwargs.add_to_json("email", "john@example.com")

# Or set JSON directly
kwargs.set_json({
    "name": "John Doe",
    "email": "john@example.com"
})

response = api.post("https://api.example.com/users", **kwargs.kwargs)
```

#### PUT/PATCH Request

```python
kwargs = PlaywrightRequestKwargs()
kwargs.set_json({"name": "Jane Doe"})

response = api.put("https://api.example.com/users/1", **kwargs.kwargs)
response = api.patch("https://api.example.com/users/1", **kwargs.kwargs)
```

#### DELETE Request

```python
response = api.delete("https://api.example.com/users/1")
```

### Response Validation

```python
# Status code validation
response.is_status_code(200)
response.is_status_code_in_range(200, 299)

# Check if response is OK (2xx)
if response.is_ok():
    print("Request successful!")

# Header validation
response.validate_header("Content-Type", "application/json")
response.validate_header_contains("Content-Type", "json")
response.validate_content_type("application/json")

# Get response data
json_data = response.get_json()
text_data = response.get_text()
binary_data = response.get_body()
```

### JSON Validation

```python
# Validate JSON node exists
response.json_validator.validate_node_in_response_body("userId")

# Validate JSON node with expected value
response.json_validator.validate_node_in_response_body("status", "success")

# JSONPath validation
response.json_validator.validate_node_with_jsonpath("$.users[0].name", "John Doe")

# Validate multiple values
expected_names = ["John", "Jane", "Bob"]
response.json_validator.validate_node_list_with_jsonpath("$.users[*].name", expected_names)

# Get value by JSONPath
user_count = response.json_validator.get_value_by_jsonpath("$.pagination.total")
```

## Advanced Features

### Authentication

#### Bearer Token

```python
from collab.restapi.request.playwright_auth import PlaywrightAuth

auth = PlaywrightAuth()

# Set bearer token
auth_headers = auth.set_bearer_token("your-access-token")

# Use in request
kwargs = PlaywrightRequestKwargs()
kwargs.add_multiple_headers(auth_headers)
response = api.get("/protected-resource", **kwargs.kwargs)
```

#### API Key

```python
auth = PlaywrightAuth()
auth_headers = auth.set_api_key("your-api-key", header_name="X-API-Key")

kwargs = PlaywrightRequestKwargs()
kwargs.add_multiple_headers(auth_headers)
response = api.get("/protected-resource", **kwargs.kwargs)
```

#### Basic Authentication

```python
auth = PlaywrightAuth()
auth_headers = auth.create_basic_auth_header("username", "password")

kwargs = PlaywrightRequestKwargs()
kwargs.add_multiple_headers(auth_headers)
response = api.get("/protected-resource", **kwargs.kwargs)
```

#### Cookie-based Authentication

```python
auth = PlaywrightAuth()

# Add cookies
auth.add_cookie("session_id", "abc123", domain="api.example.com")
auth.add_cookie("user_token", "xyz789", domain="api.example.com")

# Save storage state
auth.save_storage_state("auth_state.json")

# Load storage state (in another test)
auth.load_storage_state("auth_state.json")

# Use storage state in new context
context = context_manager.create_context(
    storage_state=auth.get_storage_state()
)
```

### File Upload

#### Single File Upload

```python
from collab.restapi.request.playwright_file_handler import PlaywrightFileHandler

# Prepare file
file_data = PlaywrightFileHandler.prepare_file_upload(
    file_path="./data/document.pdf",
    field_name="file"
)

# Upload
kwargs = PlaywrightRequestKwargs()
# Add multipart data
response = api.post(
    "https://api.example.com/upload",
    multipart=file_data
)
```

#### Multiple Files Upload

```python
files = [
    {"path": "./file1.pdf"},
    {"path": "./file2.jpg", "content_type": "image/jpeg"}
]

file_data = PlaywrightFileHandler.prepare_multiple_files(files, field_name="files")

response = api.post(
    "https://api.example.com/upload",
    multipart=file_data
)
```

#### Multipart with Fields and Files

```python
multipart_data = PlaywrightFileHandler.create_multipart_data(
    fields={"description": "My document", "category": "reports"},
    files={"file": "./document.pdf"}
)

response = api.post(
    "https://api.example.com/upload",
    multipart=multipart_data
)
```

### File Download

```python
# Download file
response = api.get("https://api.example.com/download/report.pdf")

# Save to file
PlaywrightFileHandler.save_response_to_file(
    response,
    file_path="./downloads/report.pdf"
)

# Validate downloaded file
PlaywrightFileHandler.validate_file_exists("./downloads/report.pdf")
PlaywrightFileHandler.validate_file_size(
    "./downloads/report.pdf",
    min_size=1024,  # 1 KB minimum
    max_size=10485760  # 10 MB maximum
)
```

### Network Interception and Mocking

**Note**: Network interception requires a Page object (browser context). Best used with UI + API testing.

```python
from playwright.sync_api import sync_playwright
from collab.restapi.request.playwright_interceptor import PlaywrightInterceptor, PlaywrightMock

# Create browser page (needed for interception)
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    
    # Create interceptor
    interceptor = PlaywrightInterceptor(page=page)
    
    # Mock a response
    mock_data = {"status": "mocked", "data": []}
    interceptor.mock_response(
        url_pattern="**/api/users**",
        status=200,
        body=mock_data
    )
    
    # Make request (will be mocked)
    page.goto("https://example.com")  # Page that calls /api/users
    
    browser.close()
```

#### Mock Response Examples

```python
from collab.restapi.request.playwright_interceptor import PlaywrightMock

# Success response
success_mock = PlaywrightMock.success_response(
    data={"users": [{"id": 1, "name": "Test User"}]},
    status=200
)

# Error response
error_mock = PlaywrightMock.error_response(
    message="Internal server error",
    status=500,
    error_code="ERR_500"
)

# Response from file
file_mock = PlaywrightMock.from_file(
    file_path="./mocks/users_response.json",
    content_type="application/json"
)

# Paginated response
paginated_mock = PlaywrightMock.paginated_response(
    items=[{"id": i, "name": f"User {i}"} for i in range(100)],
    page=1,
    per_page=10
)
```

### Decorators

#### Retry on Failure

```python
from collab.restapi.request.playwright_decorators import retry_on_failure

@retry_on_failure(max_retries=3, delay=1.0, backoff=2.0)
def get_unstable_endpoint():
    api = PlaywrightAPIWrapper()
    return api.get("https://api.example.com/unstable")

response = get_unstable_endpoint()
```

#### Logging

```python
from collab.restapi.request.playwright_decorators import log_request

@log_request(include_response=True, include_timing=True)
def make_api_call():
    api = PlaywrightAPIWrapper()
    return api.get("https://api.example.com/users")

response = make_api_call()
```

#### Performance Measurement

```python
from collab.restapi.request.playwright_decorators import measure_performance

@measure_performance(threshold_ms=1000, warn_on_slow=True)
def slow_operation():
    api = PlaywrightAPIWrapper()
    return api.get("https://api.example.com/large-dataset")

response = slow_operation()
```

#### Caching

```python
from collab.restapi.request.playwright_decorators import cache_response

@cache_response(cache_time_seconds=300)
def get_static_data():
    api = PlaywrightAPIWrapper()
    return api.get("https://api.example.com/static-config")

# First call - makes actual request
response1 = get_static_data()

# Second call within 5 minutes - returns cached result
response2 = get_static_data()
```

#### Rate Limiting

```python
from collab.restapi.request.playwright_decorators import rate_limit

@rate_limit(calls_per_second=2.0)
def call_rate_limited_api():
    api = PlaywrightAPIWrapper()
    return api.get("https://api.example.com/rate-limited")

# These calls will be automatically spaced out
for i in range(10):
    response = call_rate_limited_api()
```

## Examples

### Complete Test Example

```python
import pytest
from collab.restapi.request.playwright_wrapper import PlaywrightAPIContext, PlaywrightAPIWrapper
from collab.restapi.request.playwright_kwargs import PlaywrightRequestKwargs
from collab.restapi.request.playwright_auth import PlaywrightAuth

class TestUserAPI:
    @pytest.fixture(scope="class")
    def api_context(self):
        """Setup API context for tests."""
        context_mgr = PlaywrightAPIContext()
        context_mgr.initialize(base_url="https://api.example.com")
        yield context_mgr
        context_mgr.dispose()
    
    @pytest.fixture(scope="class")
    def api_client(self, api_context):
        """Setup API client."""
        return PlaywrightAPIWrapper(context_manager=api_context)
    
    def test_get_users(self, api_client):
        """Test getting list of users."""
        response = api_client.get("/users")
        
        # Validate response
        response.is_status_code(200)
        response.validate_content_type("application/json")
        
        # Validate JSON structure
        users = response.get_json()
        assert isinstance(users, list)
        assert len(users) > 0
    
    def test_create_user(self, api_client):
        """Test creating a new user."""
        # Prepare request data
        kwargs = PlaywrightRequestKwargs()
        kwargs.set_json({
            "name": "Test User",
            "email": "test@example.com"
        })
        
        # Make request
        response = api_client.post("/users", **kwargs.kwargs)
        
        # Validate response
        response.is_status_code(201)
        
        # Validate created user
        user_data = response.get_json()
        assert user_data["name"] == "Test User"
        assert user_data["email"] == "test@example.com"
        assert "id" in user_data
    
    def test_authenticated_request(self, api_client):
        """Test making authenticated request."""
        # Setup authentication
        auth = PlaywrightAuth()
        auth_headers = auth.set_bearer_token("test-token-123")
        
        # Make authenticated request
        kwargs = PlaywrightRequestKwargs()
        kwargs.add_multiple_headers(auth_headers)
        
        response = api_client.get("/protected/profile", **kwargs.kwargs)
        
        # Validate response
        response.is_status_code(200)
```

## Integration with Existing Framework

### Using with BasePathPlaywright

```python
from collab.restapi.base.base_path_playwright import BasePathPlaywright

class Users(BasePathPlaywright):
    """Users API endpoints."""
    
    def __init__(self, client):
        super().__init__(client)
    
    def get_all_users(self, **kwargs):
        """Get all users."""
        url = self.get_full_url("/users")
        return self.playwright_client.get(url, **kwargs)
    
    def get_user_by_id(self, user_id, **kwargs):
        """Get user by ID."""
        url = self.get_full_url(f"/users/{user_id}")
        return self.playwright_client.get(url, **kwargs)
    
    def create_user(self, **kwargs):
        """Create new user."""
        url = self.get_full_url("/users")
        return self.playwright_client.post(url, **kwargs)
```

### Client Setup

```python
from collab.restapi.request.playwright_wrapper import PlaywrightAPIContext
from collab.restapi.request.playwright_kwargs import PlaywrightRequestKwargs
from collab.core.utils.config_reader import ConfigReader

class PlaywrightAPIClient:
    """Client for Playwright API testing."""
    
    def __init__(self, config):
        self.config = config
        self.logger = LoggerFactory.get_logger("API")
        self.env = RequestEnv()
        self.playwright_req_kwargs = PlaywrightRequestKwargs()
        self.playwright_context_manager = PlaywrightAPIContext()
        
        # Initialize context with base URL
        base_url = config.environment.get("urls", "base_url")
        self.playwright_context_manager.initialize(base_url=base_url)
        
        # Initialize path objects
        self.users = Users(self)
```

### Pytest Fixtures

```python
import pytest
from collab.restapi.request.playwright_wrapper import PlaywrightAPIContext, PlaywrightAPIWrapper

@pytest.fixture(scope="session")
def playwright_api_context():
    """Session-level Playwright API context."""
    context_mgr = PlaywrightAPIContext()
    context_mgr.initialize()
    yield context_mgr
    context_mgr.dispose()

@pytest.fixture()
def playwright_api_client(playwright_api_context):
    """Function-level Playwright API client."""
    return PlaywrightAPIWrapper(context_manager=playwright_api_context)
```

## Migration Guide

### From Requests to Playwright API

#### Before (Requests)

```python
from collab.restapi.request.request_wrapper import RequestWrapper

client = RequestWrapper()
response = client.get("https://api.example.com/users")
response.is_status_code(200)
data = response.response.json()
```

#### After (Playwright API)

```python
from collab.restapi.request.playwright_wrapper import PlaywrightAPIWrapper

api = PlaywrightAPIWrapper()
response = api.get("https://api.example.com/users")
response.is_status_code(200)
data = response.get_json()
```

### Key Differences

| Aspect | Requests | Playwright API |
|--------|----------|----------------|
| Response JSON | `response.response.json()` | `response.get_json()` |
| Response Text | `response.response.text` | `response.get_text()` |
| Response Body | `response.response.content` | `response.get_body()` |
| Status Code | `response.response.status_code` | `response.response.status` |
| Headers | `response.response.headers` | `response.get_headers()` |

## API Reference

See individual module documentation:

- `playwright_wrapper.py` - Main request wrapper
- `playwright_kwargs.py` - Request parameter builder
- `playwright_response_validator.py` - Response validation
- `playwright_auth.py` - Authentication utilities
- `playwright_file_handler.py` - File operations
- `playwright_interceptor.py` - Network mocking
- `playwright_decorators.py` - Utility decorators

## Best Practices

1. **Use Context Managers**: Always use context managers or explicit cleanup
2. **Reuse Contexts**: Share contexts across tests for better performance
3. **Validate Responses**: Always validate status codes and critical data
4. **Use Type Hints**: Leverage type hints for better IDE support
5. **Log Requests**: Use logging decorators for debugging
6. **Handle Errors**: Use try-except blocks for external API calls
7. **Cache When Appropriate**: Cache static/config endpoints
8. **Rate Limit**: Respect API rate limits with decorators
9. **Clean Up Files**: Delete temporary files after tests
10. **Share Auth State**: Use storage state for consistent authentication

## Troubleshooting

### Common Issues

#### 1. Context Not Initialized

```python
# Problem
api = PlaywrightAPIWrapper()  # Context not ready

# Solution
context_mgr = PlaywrightAPIContext()
context_mgr.initialize()
api = PlaywrightAPIWrapper(context_manager=context_mgr)
```

#### 2. Request Timeout

```python
# Solution: Increase timeout
kwargs = PlaywrightRequestKwargs()
kwargs.set_timeout(30000)  # 30 seconds
response = api.get("/slow-endpoint", **kwargs.kwargs)
```

#### 3. SSL/HTTPS Errors

```python
# Solution: Ignore HTTPS errors (not recommended for production)
kwargs = PlaywrightRequestKwargs()
kwargs.set_ignore_https_errors(True)
response = api.get("https://self-signed.example.com", **kwargs.kwargs)
```

#### 4. File Upload Issues

```python
# Ensure file exists before upload
from collab.restapi.request.playwright_file_handler import PlaywrightFileHandler

PlaywrightFileHandler.validate_file_exists("./file.pdf")
file_data = PlaywrightFileHandler.prepare_file_upload("./file.pdf")
```

### Debug Mode

Enable detailed logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

---

## Support

For issues and questions:
- Check existing tests in `tests/api/` for examples
- Review code documentation in source files
- Contact framework maintainers

**Happy API Testing with Playwright!** 🎭
