**MANDATORY:** All conftest files use `PlaywrightManager` as the single Playwright instance for both UI (browser pages) and API (`APIRequestContext`). Do NOT use `PlaywrightBrowser` or Python `requests`.

#### Why PlaywrightManager?
- Single Playwright process for UI + API -- no conflicts
- API context can share cookies/auth with browser when needed
- Session-scoped singleton -- efficient resource management
- Built-in API methods (`api_get`, `api_post`, etc.)

---

### UI-Only conftest.py Template

**Location:** `tests/conftest.py`

```python
"""Shared Fixtures for UI Testing with Playwright"""
import os
import time
import pytest

from collab.core.utils.config_reader import ConfigReader
from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.utils.playwright_manager import PlaywrightManager

logger = LoggerFactory.get_logger("TEST")


@pytest.fixture(scope='session')
def playwright_manager():
    """Session-level PlaywrightManager singleton."""
    manager = PlaywrightManager.get_instance()
    manager.start()
    yield manager
    manager.dispose()
    PlaywrightManager.reset_instance()


@pytest.fixture(scope='session')
def prop():
    """Load configuration properties."""
    ConfigReader.load_all_configs()
    return ConfigReader


@pytest.fixture()
def page(playwright_manager, prop):
    """Function-scoped Playwright page."""
    browser_name = prop.common.get("browser", "test.playwright.browser") or "chromium"
    headless = prop.common.get("browser", "test.playwright.headless") == "true"

    result = playwright_manager.get_browser_page(
        browser_type=browser_name,
        headless=headless
    )
    page_obj = result["page"]

    default_timeout = prop.common.get("waits", "test.wait.default")
    if default_timeout:
        page_obj.set_default_timeout(float(default_timeout) * 1000)

    yield page_obj

    # Cleanup: close page and context, keep browser alive for session
    try:
        page_obj.close()
        if result.get("context"):
            result["context"].close()
    except Exception:
        pass
    playwright_manager.default_page = None
    playwright_manager.default_context = None


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "test_status_" + rep.when, rep)


@pytest.fixture(scope="function", autouse=True)
def take_screenshot_as_per_status(request, prop):
    yield
    page_ref = None
    try:
        if 'page' in request.fixturenames:
            page_ref = request.getfixturevalue('page')
    except Exception:
        pass
    if not page_ref:
        return
    if request.node.test_status_setup.passed:
        screenshot_config = prop.common.get("screenshots", "test.screenshot.capture")
        time_string = ""
        if prop.common.get("screenshots", "test.screenshot.appendtimestring") == "true":
            time_string = time.strftime("%Y%m%d-%H%M%S")
        if request.node.test_status_call.failed and screenshot_config in ("failed", "all"):
            _save_screenshot(page_ref, request, prop, "failed", time_string)
        elif request.node.test_status_call.passed and screenshot_config in ("passed", "all"):
            _save_screenshot(page_ref, request, prop, "passed", time_string)


def _save_screenshot(page_ref, request, prop, status, time_string):
    directory = prop.common.get("screenshots", "test.screenshot.directory") + status + "/"
    try:
        name = f"screenshot_pw_{request.node.name}_{status}_{time_string}.png"
        if not os.path.exists(directory):
            os.makedirs(directory)
        page_ref.screenshot(path=directory + name, full_page=True)
        logger.info(f"Screenshot saved: {directory + name}")
    except Exception as e:
        logger.warning(f"Could not take screenshot: {e}")
```

---

### API-Only conftest.py Template

**Location:** `tests/api/conftest.py`

```python
"""Shared Fixtures for API Testing with Playwright"""
import pytest

from collab.core.utils.config_reader import ConfigReader
from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.utils.playwright_manager import PlaywrightManager

logger = LoggerFactory.get_logger("TEST")


@pytest.fixture(scope='session')
def playwright_manager():
    """Session-level PlaywrightManager singleton."""
    manager = PlaywrightManager.get_instance()
    manager.start()
    yield manager
    manager.dispose()
    PlaywrightManager.reset_instance()


@pytest.fixture(scope='session')
def prop():
    """Load configuration properties."""
    ConfigReader.load_all_configs()
    return ConfigReader


@pytest.fixture(scope='session')
def api_context(playwright_manager, prop):
    """Session-level Playwright API context with base_url from config."""
    base_url = prop.environment.get("urls", "test.api.base_url")
    ctx = playwright_manager.create_api_context(
        name="default",
        base_url=base_url,
        ignore_https_errors=True
    )
    yield ctx
    playwright_manager.dispose_api_context("default")
```

---

### Hybrid UI + API conftest.py Template

**Location:** `tests/conftest.py` (single file for both UI and API tests)

```python
"""Shared Fixtures for Hybrid UI + API Testing with Playwright"""
import os
import time
import pytest

from collab.core.utils.config_reader import ConfigReader
from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.utils.playwright_manager import PlaywrightManager

logger = LoggerFactory.get_logger("TEST")


# --- Session-scoped: single PlaywrightManager for everything ---

@pytest.fixture(scope='session')
def playwright_manager():
    """Session-level PlaywrightManager singleton for UI + API."""
    manager = PlaywrightManager.get_instance()
    manager.start()
    yield manager
    manager.dispose()
    PlaywrightManager.reset_instance()


@pytest.fixture(scope='session')
def prop():
    """Load configuration properties."""
    ConfigReader.load_all_configs()
    return ConfigReader


# --- UI fixture ---

@pytest.fixture()
def page(playwright_manager, prop):
    """Function-scoped Playwright page for UI tests."""
    browser_name = prop.common.get("browser", "test.playwright.browser") or "chromium"
    headless = prop.common.get("browser", "test.playwright.headless") == "true"

    result = playwright_manager.get_browser_page(
        browser_type=browser_name,
        headless=headless
    )
    page_obj = result["page"]

    default_timeout = prop.common.get("waits", "test.wait.default")
    if default_timeout:
        page_obj.set_default_timeout(float(default_timeout) * 1000)

    yield page_obj

    try:
        page_obj.close()
        if result.get("context"):
            result["context"].close()
    except Exception:
        pass
    playwright_manager.default_page = None
    playwright_manager.default_context = None


# --- API fixture ---

@pytest.fixture(scope='session')
def api_context(playwright_manager, prop):
    """Session-level Playwright API context with base_url from config."""
    base_url = prop.environment.get("urls", "test.api.base_url")
    ctx = playwright_manager.create_api_context(
        name="default",
        base_url=base_url,
        ignore_https_errors=True
    )
    yield ctx
    playwright_manager.dispose_api_context("default")


# --- Reporting hooks and screenshot fixture ---

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "test_status_" + rep.when, rep)


@pytest.fixture(scope="function", autouse=True)
def take_screenshot_as_per_status(request, prop):
    yield
    page_ref = None
    try:
        if 'page' in request.fixturenames:
            page_ref = request.getfixturevalue('page')
    except Exception:
        pass
    if not page_ref:
        return  # API-only test, skip screenshot
    if request.node.test_status_setup.passed:
        screenshot_config = prop.common.get("screenshots", "test.screenshot.capture")
        time_string = ""
        if prop.common.get("screenshots", "test.screenshot.appendtimestring") == "true":
            time_string = time.strftime("%Y%m%d-%H%M%S")
        if request.node.test_status_call.failed and screenshot_config in ("failed", "all"):
            _save_screenshot(page_ref, request, prop, "failed", time_string)
        elif request.node.test_status_call.passed and screenshot_config in ("passed", "all"):
            _save_screenshot(page_ref, request, prop, "passed", time_string)


def _save_screenshot(page_ref, request, prop, status, time_string):
    directory = prop.common.get("screenshots", "test.screenshot.directory") + status + "/"
    try:
        name = f"screenshot_pw_{request.node.name}_{status}_{time_string}.png"
        if not os.path.exists(directory):
            os.makedirs(directory)
        page_ref.screenshot(path=directory + name, full_page=True)
        logger.info(f"Screenshot saved: {directory + name}")
    except Exception as e:
        logger.warning(f"Could not take screenshot: {e}")
```

**Key point:** Both `page` and `api_context` come from the SAME `PlaywrightManager` instance. A hybrid test uses both:
```python
def test_create_via_api_verify_in_ui(self, page, prop, api_context):
    ...
```

---

### Required config.ini Sections

```ini
[browser]
test.environment = local
test.playwright.browser = chromium
test.playwright.headless = false

[waits]
test.wait.long = 15
test.wait.default = 10
test.wait.short = 5
test.wait.timeout = 20

[screenshots]
test.screenshot.capture = failed
test.screenshot.directory = reports/screenshots/
test.screenshot.appendtimestring = true
```

Ensure these sections exist in `configuration/common/config.ini` before running tests.
