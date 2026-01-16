"""
Playwright API Request Wrapper
Provides comprehensive API testing capabilities using Playwright's APIRequestContext.
"""
from playwright.sync_api import sync_playwright, APIRequestContext, Playwright
from typing import Dict, Any, Optional, Union
import json

from collab.core.utils.logger_factory import LoggerFactory
from collab.restapi.exceptions.playwright_exceptions import (
    PlaywrightRequestException,
    PlaywrightContextException,
    PlaywrightTimeoutException
)

logger = LoggerFactory.get_logger()


class PlaywrightAPIContext:
    """
    Manager class for Playwright APIRequestContext lifecycle.
    Handles initialization, maintenance, and disposal of API request contexts.
    """

    def __init__(self):
        """Initialize Playwright API context manager."""
        self.playwright: Optional[Playwright] = None
        self.contexts: Dict[str, APIRequestContext] = {}
        self.default_context: Optional[APIRequestContext] = None
        self._is_initialized = False

    def initialize(self, base_url: Optional[str] = None, 
                   extra_http_headers: Optional[Dict[str, str]] = None,
                   ignore_https_errors: bool = False,
                   timeout: Optional[float] = None,
                   user_agent: Optional[str] = None,
                   storage_state: Optional[Union[str, Dict]] = None) -> APIRequestContext:
        """
        Initialize Playwright and create default API request context.

        Args:
            base_url: Base URL for all requests
            extra_http_headers: Default headers for all requests
            ignore_https_errors: Whether to ignore HTTPS errors
            timeout: Default timeout for requests in milliseconds
            user_agent: Custom user agent string
            storage_state: Storage state file path or dictionary (cookies, localStorage)

        Returns:
            APIRequestContext: The default API request context

        Raises:
            PlaywrightContextException: If initialization fails
        """
        try:
            logger.info("Initializing Playwright API context")
            
            self.playwright = sync_playwright().start()
            
            # Prepare context options
            context_options = {
                "ignore_https_errors": ignore_https_errors
            }
            
            if base_url:
                context_options["base_url"] = base_url
            if extra_http_headers:
                context_options["extra_http_headers"] = extra_http_headers
            if timeout:
                context_options["timeout"] = timeout
            if user_agent:
                context_options["user_agent"] = user_agent
            if storage_state:
                if isinstance(storage_state, str):
                    # Load from file
                    with open(storage_state, 'r') as f:
                        context_options["storage_state"] = json.load(f)
                else:
                    context_options["storage_state"] = storage_state
            
            # Create API request context
            self.default_context = self.playwright.request.new_context(**context_options)
            self.contexts["default"] = self.default_context
            self._is_initialized = True
            
            logger.info("Playwright API context initialized successfully")
            return self.default_context
            
        except Exception as e:
            logger.error(f"Failed to initialize Playwright API context: {e}", exc_info=True)
            self.dispose()
            raise PlaywrightContextException(f"Failed to initialize context: {e}")

    def create_context(self, name: str = "default", **options) -> APIRequestContext:
        """
        Create a new named API request context.

        Args:
            name: Unique name for this context
            **options: Playwright API request context options

        Returns:
            APIRequestContext: The created context

        Raises:
            PlaywrightContextException: If context creation fails
        """
        try:
            if not self._is_initialized or not self.playwright:
                logger.warning("Playwright not initialized, initializing now")
                return self.initialize(**options)
            
            logger.debug(f"Creating API context: {name}")
            context = self.playwright.request.new_context(**options)
            self.contexts[name] = context
            
            if name == "default":
                self.default_context = context
            
            return context
            
        except Exception as e:
            logger.error(f"Failed to create context '{name}': {e}", exc_info=True)
            raise PlaywrightContextException(f"Failed to create context '{name}': {e}")

    def get_context(self, name: str = "default") -> Optional[APIRequestContext]:
        """
        Get an existing context by name.

        Args:
            name: Context name

        Returns:
            APIRequestContext or None if not found
        """
        return self.contexts.get(name)

    def dispose_context(self, name: str):
        """
        Dispose a specific named context.

        Args:
            name: Context name to dispose
        """
        if name in self.contexts:
            try:
                logger.debug(f"Disposing context: {name}")
                self.contexts[name].dispose()
                del self.contexts[name]
                
                if name == "default":
                    self.default_context = None
                    
            except Exception as e:
                logger.error(f"Error disposing context '{name}': {e}", exc_info=True)

    def dispose(self):
        """
        Dispose all contexts and stop Playwright.
        """
        try:
            logger.info("Disposing all Playwright API contexts")
            
            # Dispose all contexts
            for name in list(self.contexts.keys()):
                try:
                    self.contexts[name].dispose()
                except Exception as e:
                    logger.error(f"Error disposing context '{name}': {e}")
            
            self.contexts.clear()
            self.default_context = None
            
            # Stop Playwright
            if self.playwright:
                self.playwright.stop()
                self.playwright = None
            
            self._is_initialized = False
            logger.info("Playwright API contexts disposed successfully")
            
        except Exception as e:
            logger.error(f"Error during Playwright API context disposal: {e}", exc_info=True)

    def is_initialized(self) -> bool:
        """Check if context manager is initialized."""
        return self._is_initialized

    def __enter__(self):
        """Context manager entry."""
        if not self._is_initialized:
            self.initialize()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.dispose()


class PlaywrightAPIWrapper:
    """
    Main wrapper class for Playwright API requests.
    Provides HTTP methods and request/response handling.
    """

    def __init__(self, context: Optional[APIRequestContext] = None, 
                 context_manager: Optional[PlaywrightAPIContext] = None):
        """
        Initialize Playwright API wrapper.

        Args:
            context: Existing APIRequestContext to use
            context_manager: PlaywrightAPIContext manager instance
        """
        self.context_manager = context_manager
        self.context = context
        self._auto_dispose = False
        
        # If no context provided, create one
        if not self.context:
            if not self.context_manager:
                self.context_manager = PlaywrightAPIContext()
                self._auto_dispose = True
            
            if not self.context_manager.is_initialized():
                self.context = self.context_manager.initialize()
            else:
                self.context = self.context_manager.get_context()

    def raw_request(self, method: str, url: str, **kwargs) -> Any:
        """
        Make a raw API request using Playwright.

        Args:
            method: HTTP method (GET, POST, PUT, DELETE, PATCH, HEAD, OPTIONS)
            url: Request URL
            **kwargs: Request options (headers, params, data, json, timeout, etc.)

        Returns:
            Playwright APIResponse object

        Raises:
            PlaywrightRequestException: If request fails
            PlaywrightTimeoutException: If request times out
        """
        try:
            logger.debug(f"Playwright API Request: {method} {url}")
            logger.debug(f"Request options: {kwargs}")
            
            # Map common kwargs to Playwright format
            playwright_options = self._map_kwargs_to_playwright(kwargs)
            
            # Execute request based on method
            method = method.upper()
            
            if method == "GET":
                response = self.context.get(url, **playwright_options)
            elif method == "POST":
                response = self.context.post(url, **playwright_options)
            elif method == "PUT":
                response = self.context.put(url, **playwright_options)
            elif method == "DELETE":
                response = self.context.delete(url, **playwright_options)
            elif method == "PATCH":
                response = self.context.patch(url, **playwright_options)
            elif method == "HEAD":
                response = self.context.head(url, **playwright_options)
            elif method == "OPTIONS":
                response = self.context.fetch(url, method="OPTIONS", **playwright_options)
            else:
                raise PlaywrightRequestException(
                    f"Unsupported HTTP method: {method}", 
                    url=url, 
                    method=method
                )
            
            logger.debug(f"Response status: {response.status}")
            return response
            
        except Exception as e:
            if "Timeout" in str(e) or "timeout" in str(e):
                logger.error(f"Request timeout: {method} {url}", exc_info=True)
                raise PlaywrightTimeoutException(
                    f"Request timed out: {method} {url}",
                    timeout=kwargs.get('timeout')
                )
            else:
                logger.error(f"Request failed: {method} {url} - {e}", exc_info=True)
                raise PlaywrightRequestException(
                    f"Request failed: {str(e)}",
                    url=url,
                    method=method
                )

    def request(self, method: str, url: str, **kwargs):
        """
        Make an API request and return wrapped response.

        Args:
            method: HTTP method
            url: Request URL
            **kwargs: Request options

        Returns:
            PlaywrightResponseValidator: Wrapped response with validation methods
        """
        from collab.restapi.response.playwright_response_validator import PlaywrightResponseValidator
        response = self.raw_request(method, url, **kwargs)
        return PlaywrightResponseValidator(response)

    def get(self, url: str, **kwargs):
        """Execute GET request."""
        return self.request("GET", url, **kwargs)

    def post(self, url: str, **kwargs):
        """Execute POST request."""
        return self.request("POST", url, **kwargs)

    def put(self, url: str, **kwargs):
        """Execute PUT request."""
        return self.request("PUT", url, **kwargs)

    def delete(self, url: str, **kwargs):
        """Execute DELETE request."""
        return self.request("DELETE", url, **kwargs)

    def patch(self, url: str, **kwargs):
        """Execute PATCH request."""
        return self.request("PATCH", url, **kwargs)

    def head(self, url: str, **kwargs):
        """Execute HEAD request."""
        return self.request("HEAD", url, **kwargs)

    def options(self, url: str, **kwargs):
        """Execute OPTIONS request."""
        return self.request("OPTIONS", url, **kwargs)

    @staticmethod
    def _map_kwargs_to_playwright(kwargs: Dict[str, Any]) -> Dict[str, Any]:
        """
        Map common request kwargs to Playwright API format.

        Args:
            kwargs: Standard request kwargs

        Returns:
            Dict formatted for Playwright API
        """
        playwright_options = {}
        
        # Headers
        if 'headers' in kwargs:
            playwright_options['headers'] = kwargs['headers']
        
        # Query parameters
        if 'params' in kwargs:
            playwright_options['params'] = kwargs['params']
        
        # Request body - Playwright uses 'data' for everything
        if 'json' in kwargs:
            playwright_options['data'] = kwargs['json']
            # Ensure content-type is set for JSON
            if 'headers' not in playwright_options:
                playwright_options['headers'] = {}
            if 'Content-Type' not in playwright_options['headers']:
                playwright_options['headers']['Content-Type'] = 'application/json'
        elif 'data' in kwargs:
            playwright_options['data'] = kwargs['data']
        
        # Multipart form data
        if 'form' in kwargs:
            playwright_options['form'] = kwargs['form']
        
        # Multipart with files
        if 'multipart' in kwargs:
            playwright_options['multipart'] = kwargs['multipart']
        
        # Timeout
        if 'timeout' in kwargs:
            playwright_options['timeout'] = kwargs['timeout']
        
        # Fail on status code
        if 'fail_on_status_code' in kwargs:
            playwright_options['fail_on_status_code'] = kwargs['fail_on_status_code']
        
        # Ignore HTTPS errors
        if 'ignore_https_errors' in kwargs:
            playwright_options['ignore_https_errors'] = kwargs['ignore_https_errors']
        
        # Max redirects
        if 'max_redirects' in kwargs:
            playwright_options['max_redirects'] = kwargs['max_redirects']
        
        return playwright_options

    def dispose(self):
        """Dispose context if auto-created."""
        if self._auto_dispose and self.context_manager:
            self.context_manager.dispose()

    def __del__(self):
        """Cleanup on deletion."""
        if self._auto_dispose:
            try:
                self.dispose()
            except:
                pass
