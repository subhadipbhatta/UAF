# Web API Testing Strategy (Playwright Native)

Uses Playwright's built-in `APIRequestContext` via `PlaywrightManager`.

---

## Why Playwright API Instead of `requests`

- Single Playwright instance for both UI and API -- no dependency conflicts
- Shares cookies/auth state with the browser context when needed
- Built-in retries, timeouts, and HTTPS error handling
- Consistent async-safe execution model

---

## Project Structure

```
src/projects/<project>/
├── api_clients/
│   ├── __init__.py
│   ├── base_api_client.py           # Base class wrapping APIRequestContext
│   └── <resource>_api.py            # Resource-specific API methods
├── tests/
│   └── api/
│       ├── conftest.py              # API fixtures (api_context)
│       └── test_<resource>.py       # Test classes
└── configuration/
    └── environments/
        └── qa.ini                   # base_url lives here
```

---

## 1. Environment Config (`qa.ini`)

API base URL must be defined under `[urls]`:

```ini
[urls]
test.api.base_url = http://localhost:8000
```

---

## 2. Base API Client (`api_clients/base_api_client.py`)

Thin wrapper around Playwright `APIRequestContext`:

```python
from collab.core.utils.logger_factory import LoggerFactory

logger = LoggerFactory.get_logger("API")


class BaseAPIClient:
    """Base class for API clients using Playwright APIRequestContext."""

    def __init__(self, api_context):
        self.api = api_context

    def get(self, path, **kwargs):
        logger.info(f"GET {path}")
        res = self.api.get(path, **kwargs)
        logger.info(f"  -> {res.status} {res.status_text}")
        return res

    def post(self, path, **kwargs):
        logger.info(f"POST {path}")
        res = self.api.post(path, **kwargs)
        logger.info(f"  -> {res.status} {res.status_text}")
        return res

    def put(self, path, **kwargs):
        logger.info(f"PUT {path}")
        res = self.api.put(path, **kwargs)
        logger.info(f"  -> {res.status} {res.status_text}")
        return res

    def patch(self, path, **kwargs):
        logger.info(f"PATCH {path}")
        res = self.api.patch(path, **kwargs)
        logger.info(f"  -> {res.status} {res.status_text}")
        return res

    def delete(self, path, **kwargs):
        logger.info(f"DELETE {path}")
        res = self.api.delete(path, **kwargs)
        logger.info(f"  -> {res.status} {res.status_text}")
        return res
```

---

## 3. Resource API Client (`api_clients/<resource>_api.py`)

One class per resource, extending `BaseAPIClient`:

```python
from .base_api_client import BaseAPIClient


class UsersAPI(BaseAPIClient):
    """API client for /api/users endpoints."""

    BASE_PATH = "/api/users"

    def get_all(self, **kwargs):
        return self.get(self.BASE_PATH, **kwargs)

    def get_by_id(self, user_id, **kwargs):
        return self.get(f"{self.BASE_PATH}/{user_id}", **kwargs)

    def create(self, data, **kwargs):
        return self.post(self.BASE_PATH, data=data, **kwargs)

    def update(self, user_id, data, **kwargs):
        return self.put(f"{self.BASE_PATH}/{user_id}", data=data, **kwargs)

    def delete_by_id(self, user_id, **kwargs):
        return self.delete(f"{self.BASE_PATH}/{user_id}", **kwargs)

    def login(self, username, password):
        return self.post("/api/users/login", data={
            "username": username,
            "password": password
        })
```

**Rules for resource clients:**
- `BASE_PATH` -- constant for the resource root
- Methods take explicit `data` dict (not `**kwargs` magic)
- Path parameters are positional args
- Extra kwargs forwarded to Playwright (e.g. `headers`, `params`)

---

## 4. Playwright APIRequestContext -- Request Parameters

| Playwright kwarg | Purpose | Example |
|---|---|---|
| `data` | JSON body (dict) or form data (dict) | `data={"name": "Test"}` |
| `form` | URL-encoded form data | `form={"username": "admin"}` |
| `multipart` | Multipart form (file uploads) | `multipart={"file": ...}` |
| `headers` | Request headers | `headers={"Authorization": "Bearer xyz"}` |
| `params` | Query parameters | `params={"page": 1, "limit": 10}` |
| `timeout` | Request timeout (ms) | `timeout=30000` |

**Note:** `data` accepts a dict and Playwright auto-serializes it as JSON with `Content-Type: application/json`. For form data use `form` instead.

---

## 5. Playwright APIResponse -- Assertions

Endpoint methods return a Playwright `APIResponse`:

| Property / Method | Purpose | Example |
|---|---|---|
| `res.status` | HTTP status code (int) | `assert res.status == 200` |
| `res.status_text` | HTTP reason phrase | `assert res.status_text == "OK"` |
| `res.ok` | True if status 200-299 | `assert res.ok` |
| `res.json()` | Parse body as JSON | `data = res.json()` |
| `res.text()` | Body as string | `body = res.text()` |
| `res.headers` | Response headers (dict) | `ct = res.headers["content-type"]` |
| `res.url` | Final URL | `assert "/users" in res.url` |
| `res.body()` | Raw bytes | `raw = res.body()` |

**Assertion patterns:**
```python
# Status code
assert res.status == 200
assert res.ok

# JSON body
data = res.json()
assert data["name"] == "Test Item"
assert len(data["items"]) > 0

# Status + body combined
assert res.status == 201
created_id = res.json()["id"]

# Negative assertion
assert res.status == 404
assert "not found" in res.text().lower()
```

---

## 6. Authentication Patterns

### Bearer token (set once, reuse via headers)

```python
# Login and extract token
res = users_api.login("admin@test.com", "password123")
assert res.ok
token = res.json()["access_token"]

# Create a new API context with auth header for subsequent calls
auth_api_context = playwright_manager.create_api_context(
    name="auth",
    base_url=base_url,
    extra_http_headers={"Authorization": f"Bearer {token}"}
)
# Use auth context for protected endpoints
auth_users = UsersAPI(auth_api_context)
res = auth_users.get_by_id(1)
assert res.ok
```

### Per-request headers

```python
res = users_api.get_by_id(1, headers={"Authorization": f"Bearer {token}"})
```

---

## 7. Test Class Pattern

```python
import pytest
from collab.core.utils.logger_factory import LoggerFactory

logger = LoggerFactory.get_logger("TEST")


@pytest.fixture()
def users_api(api_context):
    """Create UsersAPI client from Playwright API context."""
    from projects.<project>.api_clients.users_api import UsersAPI
    return UsersAPI(api_context)


class TestUsers:

    def test_get_all_users(self, users_api, logger):
        res = users_api.get_all()
        assert res.ok
        assert res.status == 200
        logger.info(f"Got {len(res.json())} users")

    def test_create_user(self, users_api, logger):
        res = users_api.create(data={
            "email": "test@example.com",
            "password": "secret",
            "first_name": "Test",
            "last_name": "User"
        })
        assert res.status == 201
        user_id = res.json()["id"]
        logger.info(f"Created user {user_id}")

        # Cleanup
        delete_res = users_api.delete_by_id(user_id)
        assert delete_res.status == 204

    def test_get_user_by_id(self, users_api, playwright_manager, prop, logger):
        # Login for auth
        login_res = users_api.login("admin@test.com", "password123")
        assert login_res.ok
        token = login_res.json()["access_token"]

        # Create auth context
        base_url = prop.environment.get("urls", "test.api.base_url")
        auth_ctx = playwright_manager.create_api_context(
            name="auth", base_url=base_url,
            extra_http_headers={"Authorization": f"Bearer {token}"}
        )
        from projects.<project>.api_clients.users_api import UsersAPI
        auth_users = UsersAPI(auth_ctx)

        res = auth_users.get_by_id(1)
        assert res.ok
        logger.info(f"User: {res.json()}")

    def test_update_user(self, users_api, logger):
        # Create
        create_res = users_api.create(data={"email": "update@test.com", "password": "1234", "first_name": "Old", "last_name": "Name"})
        user_id = create_res.json()["id"]

        # Update
        res = users_api.update(user_id, data={"first_name": "New"})
        assert res.ok
        assert res.json()["first_name"] == "New"

        # Cleanup
        users_api.delete_by_id(user_id)

    def test_delete_user(self, users_api, logger):
        create_res = users_api.create(data={"email": "delete@test.com", "password": "1234", "first_name": "Del", "last_name": "User"})
        user_id = create_res.json()["id"]

        res = users_api.delete_by_id(user_id)
        assert res.status == 204
        logger.info(f"Deleted user {user_id}")
```

---

## 8. Cleanup Fixture Pattern

```python
@pytest.fixture()
def cleanup_resources(users_api):
    """Collect IDs during test, delete after."""
    resource_ids = []
    yield resource_ids
    for rid in resource_ids:
        users_api.delete_by_id(rid)
```

Usage in test:
```python
def test_create_multiple(self, users_api, cleanup_resources):
    for i in range(3):
        res = users_api.create(data={"email": f"u{i}@test.com", "password": "1234", "first_name": "U", "last_name": str(i)})
        if res.status == 201:
            cleanup_resources.append(res.json()["id"])
    assert len(cleanup_resources) == 3
```

---

## Rules Summary

- ALWAYS use Playwright `APIRequestContext` via `PlaywrightManager` -- NEVER use Python `requests`
- ALWAYS create resource API clients extending `BaseAPIClient`
- ALWAYS use `data=` for JSON bodies, `form=` for URL-encoded forms, `params=` for query strings
- ALWAYS assert with `res.status`, `res.ok`, `res.json()` -- NOT `ResponseValidator`
- ALWAYS set `base_url` in `configuration/environments/qa.ini` under `[urls]`
- ALWAYS log requests in `BaseAPIClient` methods
- Use `extra_http_headers` on `create_api_context()` for auth tokens that apply to all requests
- Use `headers=` kwarg on individual calls for one-off auth
