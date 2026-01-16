"""
Unified Playwright Manager Module
Manages a SINGLE Playwright instance for both UI (browser) and API functionality.
This eliminates asyncio loop conflicts when running UI and API tests together.
"""
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page, APIRequestContext, Playwright
from typing import Dict, Any, Optional, Union
import json
import threading

from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.exceptions.user_defined_exceptions import BrowserException

logger = LoggerFactory.get_logger()


class PlaywrightManager:
    """
    Unified Playwright Manager - Single instance for both UI and API testing.
    
    This class provides:
    - Browser management for UI testing (pages, contexts)
    - API request context management for API testing
    - Thread-safe singleton pattern to ensure single Playwright instance
    
    Usage:
        # Get the singleton instance
        manager = PlaywrightManager.get_instance()
        
        # For UI testing
        page = manager.get_browser_page()
        page.goto("https://example.com")
        
        # For API testing  
        api = manager.get_api_context()
        response = api.get("/users")
        
        # Cleanup
        manager.dispose()
    """
    
    _instance: Optional['PlaywrightManager'] = None
    _lock = threading.Lock()
    
    def __new__(cls):
        """Singleton pattern - ensure only one instance exists."""
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        """Initialize the Playwright manager (only runs once due to singleton)."""
        if self._initialized:
            return
            
        self.playwright: Optional[Playwright] = None
        
        # Browser (UI) related
        self.browsers: Dict[str, Browser] = {}
        self.browser_contexts: Dict[str, BrowserContext] = {}
        self.pages: Dict[str, Page] = {}
        self.default_browser: Optional[Browser] = None
        self.default_context: Optional[BrowserContext] = None
        self.default_page: Optional[Page] = None
        
        # API related
        self.api_contexts: Dict[str, APIRequestContext] = {}
        self.default_api_context: Optional[APIRequestContext] = None
        
        # State tracking
        self._is_started = False
        self._browser_config: Dict[str, Any] = {}
        self._api_config: Dict[str, Any] = {}
        
        self._initialized = True
        logger.info("PlaywrightManager instance created")
    
    @classmethod
    def get_instance(cls) -> 'PlaywrightManager':
        """Get the singleton PlaywrightManager instance."""
        return cls()
    
    @classmethod
    def reset_instance(cls):
        """Reset the singleton instance (for testing purposes)."""
        with cls._lock:
            if cls._instance is not None:
                try:
                    cls._instance.dispose()
                except:
                    pass
                cls._instance = None
    
    # ==================== Core Playwright Management ====================
    
    def start(self) -> 'PlaywrightManager':
        """
        Start the Playwright instance.
        
        Returns:
            Self for method chaining
        """
        if self._is_started and self.playwright:
            logger.debug("Playwright already started")
            return self
            
        logger.info("Starting Playwright instance")
        self.playwright = sync_playwright().start()
        self._is_started = True
        logger.info("Playwright instance started successfully")
        return self
    
    def ensure_started(self):
        """Ensure Playwright is started, start if not."""
        if not self._is_started or not self.playwright:
            self.start()
    
    def is_started(self) -> bool:
        """Check if Playwright is started."""
        return self._is_started and self.playwright is not None
    
    # ==================== Browser (UI) Management ====================
    
    def launch_browser(self, 
                       browser_type: str = "chromium",
                       headless: bool = False,
                       slow_mo: int = 0,
                       name: str = "default",
                       **launch_options) -> Browser:
        """
        Launch a browser instance.
        
        Args:
            browser_type: 'chromium', 'firefox', or 'webkit'
            headless: Run in headless mode
            slow_mo: Slow down operations by specified milliseconds
            name: Unique name for this browser instance
            **launch_options: Additional Playwright launch options
            
        Returns:
            Browser instance
        """
        self.ensure_started()
        
        logger.info(f"Launching {browser_type} browser (headless={headless}, slow_mo={slow_mo})")
        
        # Prepare launch options
        options = {
            "headless": headless,
            "slow_mo": slow_mo,
            **launch_options
        }
        
        if not headless:
            options.setdefault("args", [])
            if "--start-maximized" not in options["args"]:
                options["args"].append("--start-maximized")
        
        # Get browser type and launch
        browser_type_lower = browser_type.lower()
        if browser_type_lower in ("chromium", "chrome"):
            browser = self.playwright.chromium.launch(**options)
        elif browser_type_lower == "firefox":
            browser = self.playwright.firefox.launch(**options)
        elif browser_type_lower == "webkit":
            browser = self.playwright.webkit.launch(**options)
        else:
            raise BrowserException(f"Invalid browser type: {browser_type}")
        
        self.browsers[name] = browser
        
        if name == "default" or self.default_browser is None:
            self.default_browser = browser
        
        logger.info(f"Browser '{name}' launched successfully")
        return browser
    
    def create_browser_context(self,
                               browser_name: str = "default",
                               context_name: str = "default",
                               **context_options) -> BrowserContext:
        """
        Create a browser context.
        
        Args:
            browser_name: Name of the browser to use
            context_name: Unique name for this context
            **context_options: Playwright context options
            
        Returns:
            BrowserContext instance
        """
        browser = self.browsers.get(browser_name, self.default_browser)
        
        if not browser:
            # Launch default browser if none exists
            browser = self.launch_browser()
        
        logger.debug(f"Creating browser context '{context_name}'")
        context = browser.new_context(**context_options)
        self.browser_contexts[context_name] = context
        
        if context_name == "default" or self.default_context is None:
            self.default_context = context
        
        return context
    
    def create_page(self,
                    context_name: str = "default",
                    page_name: str = "default") -> Page:
        """
        Create a new page.
        
        Args:
            context_name: Name of the context to use
            page_name: Unique name for this page
            
        Returns:
            Page instance
        """
        context = self.browser_contexts.get(context_name, self.default_context)
        
        if not context:
            # Create default context if none exists
            context = self.create_browser_context()
        
        logger.debug(f"Creating page '{page_name}'")
        page = context.new_page()
        self.pages[page_name] = page
        
        if page_name == "default" or self.default_page is None:
            self.default_page = page
        
        return page
    
    def get_browser_page(self,
                         browser_type: str = "chromium",
                         headless: bool = False,
                         slow_mo: int = 0,
                         **context_options) -> Dict[str, Any]:
        """
        Get a complete browser setup (playwright, browser, context, page).
        Convenience method that sets up everything in one call.
        
        Args:
            browser_type: 'chromium', 'firefox', or 'webkit'
            headless: Run in headless mode
            slow_mo: Slow down operations by specified milliseconds
            **context_options: Additional context options
            
        Returns:
            Dict with 'playwright', 'browser', 'context', 'page' keys
        """
        self.ensure_started()
        
        # Launch browser if not exists
        if not self.default_browser:
            self.launch_browser(
                browser_type=browser_type,
                headless=headless,
                slow_mo=slow_mo
            )
        
        # Create context with options
        if not headless:
            context_options.setdefault("viewport", None)
            context_options.setdefault("no_viewport", True)
        
        # Create context if not exists
        if not self.default_context:
            self.create_browser_context(**context_options)
        
        # Create page if not exists
        if not self.default_page:
            self.create_page()
        
        return {
            "playwright": self.playwright,
            "browser": self.default_browser,
            "context": self.default_context,
            "page": self.default_page
        }
    
    def get_page(self, name: str = "default") -> Optional[Page]:
        """Get a page by name."""
        return self.pages.get(name, self.default_page)
    
    def new_page(self, context_name: str = "default") -> Page:
        """Create and return a new page in the specified context."""
        import uuid
        page_name = f"page_{uuid.uuid4().hex[:8]}"
        return self.create_page(context_name=context_name, page_name=page_name)
    
    def close_page(self, name: str = "default"):
        """Close a specific page."""
        if name in self.pages:
            try:
                self.pages[name].close()
                del self.pages[name]
                if name == "default":
                    self.default_page = None
                logger.debug(f"Page '{name}' closed")
            except Exception as e:
                logger.error(f"Error closing page '{name}': {e}")
    
    def close_browser_context(self, name: str = "default"):
        """Close a specific browser context."""
        if name in self.browser_contexts:
            try:
                self.browser_contexts[name].close()
                del self.browser_contexts[name]
                if name == "default":
                    self.default_context = None
                logger.debug(f"Browser context '{name}' closed")
            except Exception as e:
                logger.error(f"Error closing context '{name}': {e}")
    
    def close_browser(self, name: str = "default"):
        """Close a specific browser."""
        if name in self.browsers:
            try:
                self.browsers[name].close()
                del self.browsers[name]
                if name == "default":
                    self.default_browser = None
                logger.debug(f"Browser '{name}' closed")
            except Exception as e:
                logger.error(f"Error closing browser '{name}': {e}")
    
    # ==================== API Request Context Management ====================
    
    def create_api_context(self,
                           name: str = "default",
                           base_url: Optional[str] = None,
                           extra_http_headers: Optional[Dict[str, str]] = None,
                           ignore_https_errors: bool = True,
                           timeout: Optional[float] = None,
                           **options) -> APIRequestContext:
        """
        Create an API request context.
        
        Args:
            name: Unique name for this context
            base_url: Base URL for all requests
            extra_http_headers: Default headers for all requests
            ignore_https_errors: Whether to ignore HTTPS errors
            timeout: Default timeout for requests in milliseconds
            **options: Additional Playwright API context options
            
        Returns:
            APIRequestContext instance
        """
        self.ensure_started()
        
        logger.info(f"Creating API context '{name}'" + (f" with base_url: {base_url}" if base_url else ""))
        
        context_options = {
            "ignore_https_errors": ignore_https_errors,
            **options
        }
        
        if base_url:
            context_options["base_url"] = base_url
        if extra_http_headers:
            context_options["extra_http_headers"] = extra_http_headers
        if timeout:
            context_options["timeout"] = timeout
        
        api_context = self.playwright.request.new_context(**context_options)
        self.api_contexts[name] = api_context
        
        if name == "default" or self.default_api_context is None:
            self.default_api_context = api_context
        
        logger.info(f"API context '{name}' created successfully")
        return api_context
    
    def get_api_context(self, name: str = "default") -> Optional[APIRequestContext]:
        """Get an API context by name."""
        return self.api_contexts.get(name, self.default_api_context)
    
    def dispose_api_context(self, name: str = "default"):
        """Dispose a specific API context."""
        if name in self.api_contexts:
            try:
                self.api_contexts[name].dispose()
                del self.api_contexts[name]
                if name == "default":
                    self.default_api_context = None
                logger.debug(f"API context '{name}' disposed")
            except Exception as e:
                logger.error(f"Error disposing API context '{name}': {e}")
    
    # ==================== Convenience API Methods ====================
    
    def api_get(self, url: str, context_name: str = "default", **kwargs):
        """Make a GET request."""
        ctx = self.get_api_context(context_name)
        if not ctx:
            ctx = self.create_api_context(name=context_name)
        return ctx.get(url, **kwargs)
    
    def api_post(self, url: str, context_name: str = "default", **kwargs):
        """Make a POST request."""
        ctx = self.get_api_context(context_name)
        if not ctx:
            ctx = self.create_api_context(name=context_name)
        return ctx.post(url, **kwargs)
    
    def api_put(self, url: str, context_name: str = "default", **kwargs):
        """Make a PUT request."""
        ctx = self.get_api_context(context_name)
        if not ctx:
            ctx = self.create_api_context(name=context_name)
        return ctx.put(url, **kwargs)
    
    def api_patch(self, url: str, context_name: str = "default", **kwargs):
        """Make a PATCH request."""
        ctx = self.get_api_context(context_name)
        if not ctx:
            ctx = self.create_api_context(name=context_name)
        return ctx.patch(url, **kwargs)
    
    def api_delete(self, url: str, context_name: str = "default", **kwargs):
        """Make a DELETE request."""
        ctx = self.get_api_context(context_name)
        if not ctx:
            ctx = self.create_api_context(name=context_name)
        return ctx.delete(url, **kwargs)
    
    # ==================== Cleanup ====================
    
    def close_all_pages(self):
        """Close all pages."""
        for name in list(self.pages.keys()):
            self.close_page(name)
        self.default_page = None
    
    def close_all_contexts(self):
        """Close all browser contexts."""
        for name in list(self.browser_contexts.keys()):
            self.close_browser_context(name)
        self.default_context = None
    
    def close_all_browsers(self):
        """Close all browsers."""
        for name in list(self.browsers.keys()):
            self.close_browser(name)
        self.default_browser = None
    
    def dispose_all_api_contexts(self):
        """Dispose all API contexts."""
        for name in list(self.api_contexts.keys()):
            self.dispose_api_context(name)
        self.default_api_context = None
    
    def dispose(self):
        """
        Dispose all resources and stop Playwright.
        Cleans up everything: pages, contexts, browsers, API contexts.
        """
        logger.info("Disposing PlaywrightManager resources")
        
        try:
            # Close UI resources
            self.close_all_pages()
            self.close_all_contexts()
            self.close_all_browsers()
            
            # Dispose API resources
            self.dispose_all_api_contexts()
            
            # Stop Playwright
            if self.playwright:
                self.playwright.stop()
                self.playwright = None
            
            self._is_started = False
            logger.info("PlaywrightManager resources disposed successfully")
            
        except Exception as e:
            logger.error(f"Error during PlaywrightManager disposal: {e}", exc_info=True)
    
    def __enter__(self) -> 'PlaywrightManager':
        """Context manager entry."""
        self.start()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.dispose()


# ==================== Backwards Compatibility Layer ====================

class PlaywrightAPIContextAdapter:
    """
    Adapter class that wraps PlaywrightManager to provide the same interface
    as the old PlaywrightAPIContext class for backwards compatibility.
    """
    
    def __init__(self, manager: Optional[PlaywrightManager] = None):
        self._manager = manager or PlaywrightManager.get_instance()
        self._is_initialized = False
    
    @property
    def playwright(self):
        return self._manager.playwright
    
    @property
    def default_context(self):
        return self._manager.default_api_context
    
    @property
    def contexts(self):
        return self._manager.api_contexts
    
    def initialize(self, base_url: Optional[str] = None, **options) -> APIRequestContext:
        """Initialize API context using the shared manager."""
        self._manager.ensure_started()
        ctx = self._manager.create_api_context(base_url=base_url, **options)
        self._is_initialized = True
        return ctx
    
    def is_initialized(self) -> bool:
        return self._is_initialized and self._manager.is_started()
    
    def get_context(self, name: str = "default") -> Optional[APIRequestContext]:
        return self._manager.get_api_context(name)
    
    def create_context(self, name: str = "default", **options) -> APIRequestContext:
        return self._manager.create_api_context(name=name, **options)
    
    def dispose_context(self, name: str):
        self._manager.dispose_api_context(name)
    
    def dispose(self):
        """Dispose API contexts but don't stop the shared Playwright instance."""
        self._manager.dispose_all_api_contexts()
        self._is_initialized = False
