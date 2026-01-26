"""
Live Browser & DOM Tools
=========================

Tools for:
- Browser Session Manager: Start/stop/reuse Playwright sessions
- DOM Scanner: Extract elements with selectors
- Network Recorder: Capture API calls during interaction
- Selector Generator: Build robust locators

Uses its own Playwright instance independent of the framework.
"""

import os
import json
import base64
from typing import Optional, List, Dict, Any
from datetime import datetime
from playwright.sync_api import sync_playwright, Playwright, Browser, BrowserContext, Page

from mcp_server import mcp, DEFAULT_PROJECT_PATH
from mcp_server.utils import auto_correct, classify_error


# MCP Server's own Playwright instance (independent of framework)
class MCPPlaywrightManager:
    """Singleton Playwright manager for MCP server tools."""
    
    _instance = None
    
    def __init__(self):
        self._playwright: Optional[Playwright] = None
        self._browser: Optional[Browser] = None
        self._context: Optional[BrowserContext] = None
        self._page: Optional[Page] = None
        self._browser_type: str = "chromium"
        self._headless: bool = False
    
    @classmethod
    def get_instance(cls) -> "MCPPlaywrightManager":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance
    
    def start(
        self,
        browser_type: str = "chromium",
        headless: bool = False,
        slow_mo: int = 0,
        viewport_width: int = 1920,
        viewport_height: int = 1080
    ) -> Page:
        """Start Playwright and return a page."""
        if self._page is not None:
            return self._page
        
        self._playwright = sync_playwright().start()
        self._browser_type = browser_type
        self._headless = headless
        
        # Get browser launcher
        if browser_type == "firefox":
            launcher = self._playwright.firefox
        elif browser_type == "webkit":
            launcher = self._playwright.webkit
        else:
            launcher = self._playwright.chromium
        
        self._browser = launcher.launch(headless=headless, slow_mo=slow_mo)
        
        # Create context with viewport
        if headless:
            self._context = self._browser.new_context(
                viewport={"width": viewport_width, "height": viewport_height}
            )
        else:
            self._context = self._browser.new_context(no_viewport=True)
        
        self._page = self._context.new_page()
        return self._page
    
    @property
    def page(self) -> Optional[Page]:
        return self._page
    
    @property
    def browser(self) -> Optional[Browser]:
        return self._browser
    
    @property
    def browser_type(self) -> str:
        return self._browser_type
    
    def is_running(self) -> bool:
        return self._browser is not None and self._page is not None
    
    def stop(self):
        """Stop and cleanup Playwright resources."""
        if self._context:
            try:
                self._context.close()
            except Exception:
                pass
            self._context = None
        
        if self._browser:
            try:
                self._browser.close()
            except Exception:
                pass
            self._browser = None
        
        if self._playwright:
            try:
                self._playwright.stop()
            except Exception:
                pass
            self._playwright = None
        
        self._page = None


def get_playwright_manager() -> MCPPlaywrightManager:
    """Get MCP's own PlaywrightManager instance."""
    return MCPPlaywrightManager.get_instance()


# ═══════════════════════════════════════════════════════════════════════════
# BROWSER SESSION MANAGER
# ═══════════════════════════════════════════════════════════════════════════

@mcp.tool()
@auto_correct(
    max_retries=3,
    corrections={
        "browser_not_started": lambda **kw: {"action": "retry_start", "message": "Retrying browser start..."}
    }
)
def start_browser_session(
    browser_type: str = "chromium",
    headless: bool = False,
    viewport_width: int = 1920,
    viewport_height: int = 1080,
    slow_mo: int = 0
) -> Dict[str, Any]:
    """
    Start or reuse a Playwright browser session.
    
    Uses PlaywrightManager singleton to ensure single browser instance.
    
    Args:
        browser_type: Browser to use (chromium, firefox, webkit)
        headless: Run in headless mode
        viewport_width: Browser viewport width
        viewport_height: Browser viewport height
        slow_mo: Slow down operations by ms (for debugging)
        
    Returns:
        Session info with browser context details
    """
    manager = get_playwright_manager()
    
    # Check if already started
    if manager.is_running():
        return {
            "status": "already_running",
            "browser_type": manager.browser_type,
            "message": "Browser session already active, reusing existing session"
        }
    
    # Start Playwright and launch browser
    manager.start(
        browser_type=browser_type,
        headless=headless,
        slow_mo=slow_mo,
        viewport_width=viewport_width,
        viewport_height=viewport_height
    )
    
    return {
        "status": "started",
        "browser_type": browser_type,
        "headless": headless,
        "viewport": {"width": viewport_width, "height": viewport_height},
        "session_id": id(manager),
        "message": f"Browser session started with {browser_type}"
    }


@mcp.tool()
def stop_browser_session() -> Dict[str, Any]:
    """
    Stop the current Playwright browser session.
    
    Returns:
        Status of the operation
    """
    manager = get_playwright_manager()
    
    if not manager.is_running():
        return {
            "status": "not_running",
            "message": "No browser session to stop"
        }
    
    manager.stop()
    
    return {
        "status": "stopped",
        "message": "Browser session stopped successfully"
    }


@mcp.tool()
def get_browser_status() -> Dict[str, Any]:
    """
    Get current browser session status.
    
    Returns:
        Browser status and configuration
    """
    manager = get_playwright_manager()
    
    is_running = manager.is_running()
    current_url = None
    page_title = None
    
    if is_running and manager.page:
        try:
            current_url = manager.page.url
            page_title = manager.page.title()
        except Exception:
            pass
    
    return {
        "is_running": is_running,
        "browser_type": manager.browser_type if is_running else None,
        "current_url": current_url,
        "page_title": page_title
    }


# ═══════════════════════════════════════════════════════════════════════════
# NAVIGATION
# ═══════════════════════════════════════════════════════════════════════════

@mcp.tool()
@auto_correct(
    max_retries=3,
    corrections={
        "browser_not_started": lambda **kw: start_browser_session(),
        "timeout": lambda **kw: {"action": "retry", "timeout": kw.get("timeout", 30000) * 2}
    }
)
def navigate_to_url(
    url: str,
    wait_until: str = "networkidle",
    timeout: int = 30000
) -> Dict[str, Any]:
    """
    Navigate to a URL in the browser.
    
    Args:
        url: URL to navigate to
        wait_until: Wait condition (load, domcontentloaded, networkidle, commit)
        timeout: Navigation timeout in ms
        
    Returns:
        Navigation result with page info
    """
    manager = get_playwright_manager()
    
    if not manager.is_running() or not manager.page:
        # Auto-correct: start browser first
        start_browser_session()
    
    page = manager.page
    page.goto(url, wait_until=wait_until, timeout=timeout)
    
    return {
        "status": "navigated",
        "url": url,
        "current_url": page.url,
        "page_title": page.title(),
        "timestamp": datetime.now().isoformat()
    }


# ═══════════════════════════════════════════════════════════════════════════
# DOM SCANNER
# ═══════════════════════════════════════════════════════════════════════════

@mcp.tool()
@auto_correct(
    max_retries=2,
    corrections={
        "browser_not_started": lambda **kw: start_browser_session()
    }
)
def scan_dom_elements(
    element_types: Optional[List[str]] = None,
    include_shadow_dom: bool = False,
    max_elements: int = 100,
    container_selector: Optional[str] = None
) -> Dict[str, Any]:
    """
    Scan the current page DOM and extract interactive elements.
    
    Args:
        element_types: Types to scan (button, input, link, select, etc.)
        include_shadow_dom: Whether to pierce shadow DOM boundaries
        max_elements: Maximum elements to return
        container_selector: Optional CSS selector to limit scan to container
        
    Returns:
        Dictionary with elements grouped by type, including selectors
    """
    manager = get_playwright_manager()
    
    if not manager.is_running() or not manager.page:
        return {"error": "Browser not started. Call start_browser_session first."}
    
    page = manager.page
    
    # Default element types
    if not element_types:
        element_types = ["button", "input", "a", "select", "textarea", "form"]
    
    # Build selector
    base_selector = container_selector if container_selector else "body"
    
    results = {
        "url": page.url,
        "scanned_at": datetime.now().isoformat(),
        "elements": {},
        "total_count": 0,
        "shadow_dom_scanned": include_shadow_dom
    }
    
    for elem_type in element_types:
        if include_shadow_dom:
            # Use pierce selector for shadow DOM
            selector = f"{base_selector} >> *css={elem_type}"
        else:
            selector = f"{base_selector} {elem_type}"
        
        try:
            locators = page.locator(selector)
            count = min(locators.count(), max_elements)
            
            elem_list = []
            for i in range(count):
                elem = locators.nth(i)
                try:
                    elem_info = {
                        "tag": elem_type,
                        "text": (elem.inner_text() or "")[:100],
                        "attributes": {
                            "id": elem.get_attribute("id"),
                            "name": elem.get_attribute("name"),
                            "class": elem.get_attribute("class"),
                            "type": elem.get_attribute("type"),
                            "placeholder": elem.get_attribute("placeholder"),
                            "aria-label": elem.get_attribute("aria-label"),
                            "data-testid": elem.get_attribute("data-testid"),
                            "href": elem.get_attribute("href") if elem_type == "a" else None
                        },
                        "suggested_selectors": []
                    }
                    
                    # Generate selectors
                    elem_info["suggested_selectors"] = generate_selectors_for_element(elem_info["attributes"], elem_type, elem_info["text"])
                    elem_list.append(elem_info)
                except Exception:
                    continue
            
            if elem_list:
                results["elements"][elem_type] = elem_list
                results["total_count"] += len(elem_list)
        except Exception as e:
            results["elements"][elem_type] = {"error": str(e)}
    
    return results


def generate_selectors_for_element(attrs: Dict, tag: str, text: str) -> List[Dict[str, str]]:
    """Generate optimized selectors for a single element."""
    selectors = []
    
    # Priority 1: data-testid (most stable)
    if attrs.get("data-testid"):
        selectors.append({
            "type": "data-testid",
            "value": f'[data-testid="{attrs["data-testid"]}"]',
            "priority": 1
        })
    
    # Priority 2: id (usually stable)
    if attrs.get("id"):
        selectors.append({
            "type": "id",
            "value": f'#{attrs["id"]}',
            "priority": 2
        })
    
    # Priority 3: aria-label (accessible)
    if attrs.get("aria-label"):
        selectors.append({
            "type": "aria",
            "value": f'[aria-label="{attrs["aria-label"]}"]',
            "priority": 3
        })
    
    # Priority 4: name attribute (for forms)
    if attrs.get("name"):
        selectors.append({
            "type": "name",
            "value": f'[name="{attrs["name"]}"]',
            "priority": 4
        })
    
    # Priority 5: class + tag combination
    if attrs.get("class"):
        classes = attrs["class"].split()[:2]  # Use first 2 classes
        if classes:
            class_selector = ".".join(classes)
            selectors.append({
                "type": "class",
                "value": f'{tag}.{class_selector}',
                "priority": 5
            })
    
    # Priority 6: text content (for buttons/links)
    if text and len(text) < 50:
        selectors.append({
            "type": "text",
            "value": f'text="{text}"',
            "priority": 6
        })
    
    return sorted(selectors, key=lambda x: x["priority"])


@mcp.tool()
@auto_correct(
    max_retries=2,
    corrections={
        "element_not_found": lambda **kw: {"action": "scan_page", "message": "Element not found, rescanning page..."}
    }
)
def generate_optimized_selector(
    element_description: str,
    strategy: str = "auto"
) -> Dict[str, Any]:
    """
    Generate an optimized, robust selector for an element.
    
    Args:
        element_description: Description of the element to find
        strategy: Selector strategy (auto, css, xpath, text, role)
        
    Returns:
        Optimized selectors with stability scores
    """
    manager = get_playwright_manager()
    
    if not manager.is_running() or not manager.page:
        return {"error": "Browser not started"}
    
    page = manager.page
    
    # Try to find element by text/description
    candidates = []
    
    try:
        # Search by text content
        text_locator = page.locator(f'text="{element_description}"')
        if text_locator.count() > 0:
            for i in range(min(text_locator.count(), 5)):
                elem = text_locator.nth(i)
                candidates.append({
                    "tag": elem.evaluate("el => el.tagName.toLowerCase()"),
                    "text": element_description,
                    "id": elem.get_attribute("id"),
                    "name": elem.get_attribute("name"),
                    "class": elem.get_attribute("class"),
                    "data-testid": elem.get_attribute("data-testid"),
                    "aria-label": elem.get_attribute("aria-label")
                })
    except Exception:
        pass
    
    try:
        # Search by aria-label
        aria_locator = page.locator(f'[aria-label*="{element_description}"]')
        if aria_locator.count() > 0:
            for i in range(min(aria_locator.count(), 5)):
                elem = aria_locator.nth(i)
                candidates.append({
                    "tag": elem.evaluate("el => el.tagName.toLowerCase()"),
                    "text": elem.inner_text() or "",
                    "id": elem.get_attribute("id"),
                    "name": elem.get_attribute("name"),
                    "class": elem.get_attribute("class"),
                    "data-testid": elem.get_attribute("data-testid"),
                    "aria-label": elem.get_attribute("aria-label")
                })
    except Exception:
        pass
    
    try:
        # Search by placeholder
        placeholder_locator = page.locator(f'[placeholder*="{element_description}"]')
        if placeholder_locator.count() > 0:
            for i in range(min(placeholder_locator.count(), 5)):
                elem = placeholder_locator.nth(i)
                candidates.append({
                    "tag": elem.evaluate("el => el.tagName.toLowerCase()"),
                    "text": "",
                    "id": elem.get_attribute("id"),
                    "name": elem.get_attribute("name"),
                    "class": elem.get_attribute("class"),
                    "data-testid": elem.get_attribute("data-testid"),
                    "aria-label": elem.get_attribute("aria-label"),
                    "placeholder": elem.get_attribute("placeholder")
                })
    except Exception:
        pass
    
    if not candidates:
        return {
            "error": "Element not found",
            "description": element_description,
            "suggestion": "Try scanning the DOM first with scan_dom_elements"
        }
    
    # Generate selectors for best match (first candidate)
    best_match = candidates[0]
    selectors = generate_selectors_for_element(best_match, best_match.get("tag", "*"), best_match.get("text", ""))
    
    return {
        "element_description": element_description,
        "element_found": True,
        "element_tag": best_match.get("tag"),
        "element_text": (best_match.get("text") or "")[:100],
        "recommended_selector": selectors[0] if selectors else None,
        "all_selectors": selectors,
        "strategy_used": strategy
    }


# ═══════════════════════════════════════════════════════════════════════════
# NETWORK RECORDER
# ═══════════════════════════════════════════════════════════════════════════

# Network recording state
_network_recording = {
    "active": False,
    "requests": [],
    "responses": [],
    "start_time": None
}


@mcp.tool()
def start_network_recording(
    filter_urls: Optional[List[str]] = None,
    capture_body: bool = True
) -> Dict[str, Any]:
    """
    Start recording network requests/responses.
    
    Args:
        filter_urls: URL patterns to capture (captures all if empty)
        capture_body: Whether to capture request/response bodies
        
    Returns:
        Recording session info
    """
    global _network_recording
    
    manager = get_playwright_manager()
    
    if not manager.is_running() or not manager.page:
        return {"error": "Browser not started"}
    
    page = manager.page
    
    _network_recording = {
        "active": True,
        "requests": [],
        "responses": [],
        "start_time": datetime.now().isoformat(),
        "filter_urls": filter_urls or [],
        "capture_body": capture_body
    }
    
    # Setup network listener
    def on_request(request):
        # Apply URL filter
        if filter_urls:
            if not any(pattern in request.url for pattern in filter_urls):
                return
        
        req_data = {
            "url": request.url,
            "method": request.method,
            "headers": dict(request.headers) if capture_body else None,
            "post_data": request.post_data if capture_body else None,
            "timestamp": datetime.now().isoformat()
        }
        _network_recording["requests"].append(req_data)
    
    def on_response(response):
        # Apply URL filter
        if filter_urls:
            if not any(pattern in response.url for pattern in filter_urls):
                return
        
        resp_data = {
            "url": response.url,
            "status": response.status,
            "headers": dict(response.headers) if capture_body else None,
            "timestamp": datetime.now().isoformat()
        }
        _network_recording["responses"].append(resp_data)
    
    page.on("request", on_request)
    page.on("response", on_response)
    
    # Store handlers for cleanup
    _network_recording["handlers"] = {"request": on_request, "response": on_response}
    
    return {
        "status": "recording",
        "start_time": _network_recording["start_time"],
        "filter_urls": filter_urls,
        "message": "Network recording started"
    }


@mcp.tool()
def stop_network_recording() -> Dict[str, Any]:
    """
    Stop network recording and return captured traffic.
    
    Returns:
        Captured network requests and responses
    """
    global _network_recording
    
    manager = get_playwright_manager()
    
    if not _network_recording["active"]:
        return {"error": "No active network recording"}
    
    # Remove handlers if page is still available
    if manager.is_running() and manager.page:
        try:
            page = manager.page
            handlers = _network_recording.get("handlers", {})
            if handlers.get("request"):
                page.remove_listener("request", handlers["request"])
            if handlers.get("response"):
                page.remove_listener("response", handlers["response"])
        except Exception:
            pass
    
    result = {
        "status": "stopped",
        "start_time": _network_recording["start_time"],
        "end_time": datetime.now().isoformat(),
        "requests": _network_recording["requests"],
        "responses": _network_recording["responses"],
        "total_requests": len(_network_recording["requests"]),
        "api_endpoints_discovered": extract_api_endpoints(_network_recording["requests"])
    }
    
    _network_recording["active"] = False
    
    return result


def extract_api_endpoints(requests: List[Dict]) -> List[Dict]:
    """Extract unique API endpoints from recorded requests."""
    endpoints = {}
    
    for req in requests:
        url = req.get("url", "")
        method = req.get("method", "GET")
        
        # Skip static assets
        if any(ext in url for ext in [".js", ".css", ".png", ".jpg", ".svg", ".woff"]):
            continue
        
        # Parse URL path
        from urllib.parse import urlparse
        parsed = urlparse(url)
        path = parsed.path
        
        key = f"{method}:{path}"
        if key not in endpoints:
            endpoints[key] = {
                "method": method,
                "path": path,
                "full_url": url,
                "query_params": parsed.query,
                "count": 0
            }
        endpoints[key]["count"] += 1
    
    return list(endpoints.values())


# ═══════════════════════════════════════════════════════════════════════════
# SCREENSHOT TOOL
# ═══════════════════════════════════════════════════════════════════════════

@mcp.tool()
@auto_correct(
    max_retries=2,
    corrections={
        "browser_not_started": lambda **kw: start_browser_session()
    }
)
def take_screenshot(
    full_page: bool = False,
    selector: Optional[str] = None,
    save_path: Optional[str] = None,
    project_path: Optional[str] = None
) -> Dict[str, Any]:
    """
    Take a screenshot of the current page or element.
    
    Args:
        full_page: Capture full scrollable page
        selector: CSS selector for specific element
        save_path: Custom save path (optional)
        project_path: Project directory for reports
        
    Returns:
        Screenshot info with base64 data or file path
    """
    manager = get_playwright_manager()
    
    if not manager.is_running() or not manager.page:
        return {"error": "Browser not started"}
    
    page = manager.page
    
    # Generate filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"screenshot_{timestamp}.png"
    
    if save_path:
        file_path = save_path
    else:
        proj_path = project_path or DEFAULT_PROJECT_PATH
        reports_dir = os.path.join(proj_path, "reports", "screenshots")
        os.makedirs(reports_dir, exist_ok=True)
        file_path = os.path.join(reports_dir, filename)
    
    # Take screenshot
    if selector:
        element = page.locator(selector).first
        screenshot_bytes = element.screenshot()
    else:
        screenshot_bytes = page.screenshot(full_page=full_page)
    
    # Save to file
    with open(file_path, "wb") as f:
        f.write(screenshot_bytes)
    
    return {
        "status": "captured",
        "file_path": file_path,
        "full_page": full_page,
        "selector": selector,
        "size_bytes": len(screenshot_bytes),
        "timestamp": timestamp,
        "base64_preview": base64.b64encode(screenshot_bytes[:1024]).decode()  # First 1KB for preview
    }


# ═══════════════════════════════════════════════════════════════════════════
# ELEMENT INTERACTION
# ═══════════════════════════════════════════════════════════════════════════

@mcp.tool()
@auto_correct(
    max_retries=3,
    corrections={
        "element_not_found": lambda **kw: {"action": "wait_and_retry", "timeout": 5000},
        "timeout": lambda **kw: {"action": "scroll_into_view", "message": "Scrolling element into view..."}
    }
)
def interact_with_element(
    selector: str,
    action: str,
    value: Optional[str] = None,
    timeout: int = 10000
) -> Dict[str, Any]:
    """
    Perform an action on a page element.
    
    Args:
        selector: CSS/Playwright selector for element
        action: Action to perform (click, fill, select, hover, check, uncheck)
        value: Value for fill/select actions
        timeout: Action timeout in ms
        
    Returns:
        Action result
    """
    manager = get_playwright_manager()
    
    if not manager.is_running() or not manager.page:
        return {"error": "Browser not started"}
    
    page = manager.page
    
    supported_actions = ["click", "fill", "select", "hover", "check", "uncheck", "clear", "focus"]
    
    if action not in supported_actions:
        return {
            "error": f"Unsupported action: {action}",
            "supported_actions": supported_actions
        }
    
    try:
        element = page.locator(selector).first
        element.wait_for(timeout=timeout)
        
        if action == "click":
            element.click(timeout=timeout)
        elif action == "fill":
            element.fill(value or "", timeout=timeout)
        elif action == "select":
            element.select_option(value, timeout=timeout)
        elif action == "hover":
            element.hover(timeout=timeout)
        elif action == "check":
            element.check(timeout=timeout)
        elif action == "uncheck":
            element.uncheck(timeout=timeout)
        elif action == "clear":
            element.clear(timeout=timeout)
        elif action == "focus":
            element.focus(timeout=timeout)
        
        return {
            "status": "success",
            "selector": selector,
            "action": action,
            "value": value,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        return {
            "status": "failed",
            "selector": selector,
            "action": action,
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }
