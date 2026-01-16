"""
Playwright API Network Interception and Mocking
Provides utilities for intercepting, modifying, and mocking network requests/responses.
"""
import json
import re
from typing import Dict, Any, Optional, Callable, Union, List
from playwright.sync_api import Page, Route, Request, APIRequestContext

from collab.core.utils.logger_factory import LoggerFactory
from collab.restapi.exceptions.playwright_exceptions import PlaywrightInterceptorException

logger = LoggerFactory.get_logger()


class PlaywrightInterceptor:
    """
    Network request interceptor for Playwright API.
    Allows request/response modification, mocking, and blocking.
    """

    def __init__(self, page: Optional[Page] = None, context: Optional[APIRequestContext] = None):
        """
        Initialize interceptor with page or context.

        Args:
            page: Playwright Page object (for UI + API testing)
            context: Playwright APIRequestContext (for pure API testing)

        Note:
            For pure API testing, interception needs a Page context.
            Consider using this with UI tests or create a minimal browser context.
        """
        self.page = page
        self.context = context
        self.routes: Dict[str, Callable] = {}
        self.intercept_patterns: List[str] = []
        
        if not page:
            logger.warning("PlaywrightInterceptor works best with a Page object for request interception")

    def route(self, url_pattern: Union[str, re.Pattern], handler: Callable):
        """
        Register a route handler for URL pattern.

        Args:
            url_pattern: URL pattern (string or regex)
            handler: Handler function that receives (route, request)

        Returns:
            self for chaining

        Raises:
            PlaywrightInterceptorException: If page is not available
        """
        if not self.page:
            raise PlaywrightInterceptorException(
                "Page object required for route interception",
                pattern=str(url_pattern)
            )
        
        try:
            pattern_str = url_pattern if isinstance(url_pattern, str) else url_pattern.pattern
            self.routes[pattern_str] = handler
            self.intercept_patterns.append(pattern_str)
            
            self.page.route(url_pattern, handler)
            logger.info(f"Route registered for pattern: {pattern_str}")
            
            return self
            
        except Exception as e:
            logger.error(f"Failed to register route: {e}", exc_info=True)
            raise PlaywrightInterceptorException(f"Failed to register route: {e}", pattern=str(url_pattern))

    def unroute(self, url_pattern: Union[str, re.Pattern], handler: Optional[Callable] = None):
        """
        Unregister a route handler.

        Args:
            url_pattern: URL pattern to unregister
            handler: Optional specific handler to remove

        Returns:
            self for chaining
        """
        if not self.page:
            logger.warning("No page object available for unroute")
            return self
        
        try:
            pattern_str = url_pattern if isinstance(url_pattern, str) else url_pattern.pattern
            
            self.page.unroute(url_pattern, handler)
            
            if pattern_str in self.routes:
                del self.routes[pattern_str]
            if pattern_str in self.intercept_patterns:
                self.intercept_patterns.remove(pattern_str)
            
            logger.info(f"Route unregistered for pattern: {pattern_str}")
            
            return self
            
        except Exception as e:
            logger.error(f"Failed to unregister route: {e}", exc_info=True)
            return self

    def unroute_all(self):
        """
        Unregister all route handlers.

        Returns:
            self for chaining
        """
        if not self.page:
            logger.warning("No page object available for unroute_all")
            return self
        
        try:
            self.page.unroute_all()
            self.routes.clear()
            self.intercept_patterns.clear()
            logger.info("All routes unregistered")
            
            return self
            
        except Exception as e:
            logger.error(f"Failed to unregister all routes: {e}", exc_info=True)
            return self

    def mock_response(self, url_pattern: Union[str, re.Pattern], 
                     status: int = 200,
                     headers: Optional[Dict[str, str]] = None,
                     body: Optional[Union[str, bytes, Dict]] = None,
                     content_type: str = "application/json"):
        """
        Mock a response for matching URL pattern.

        Args:
            url_pattern: URL pattern to mock
            status: Response status code
            headers: Response headers
            body: Response body (string, bytes, or dict for JSON)
            content_type: Content type header

        Returns:
            self for chaining
        """
        if headers is None:
            headers = {}
        
        # Set content type
        if content_type and "content-type" not in {k.lower() for k in headers.keys()}:
            headers["Content-Type"] = content_type
        
        # Convert dict body to JSON string
        if isinstance(body, dict):
            body = json.dumps(body)
        
        def handler(route: Route, request: Request):
            logger.debug(f"Mocking response for: {request.url}")
            route.fulfill(
                status=status,
                headers=headers,
                body=body
            )
        
        return self.route(url_pattern, handler)

    def abort_requests(self, url_pattern: Union[str, re.Pattern], 
                      error_code: str = "failed"):
        """
        Abort requests matching URL pattern.

        Args:
            url_pattern: URL pattern to abort
            error_code: Error code (failed, aborted, timedout, etc.)

        Returns:
            self for chaining
        """
        def handler(route: Route, request: Request):
            logger.debug(f"Aborting request: {request.url}")
            route.abort(error_code)
        
        return self.route(url_pattern, handler)

    def modify_request(self, url_pattern: Union[str, re.Pattern],
                      headers: Optional[Dict[str, str]] = None,
                      post_data: Optional[Union[str, bytes, Dict]] = None):
        """
        Modify request before sending.

        Args:
            url_pattern: URL pattern to modify
            headers: Headers to add/override
            post_data: POST data to set

        Returns:
            self for chaining
        """
        def handler(route: Route, request: Request):
            logger.debug(f"Modifying request: {request.url}")
            
            overrides = {}
            
            if headers:
                # Merge with existing headers
                original_headers = request.headers
                modified_headers = {**original_headers, **headers}
                overrides["headers"] = modified_headers
            
            if post_data is not None:
                if isinstance(post_data, dict):
                    overrides["postData"] = json.dumps(post_data)
                else:
                    overrides["postData"] = post_data
            
            route.continue_(**overrides)
        
        return self.route(url_pattern, handler)

    def delay_response(self, url_pattern: Union[str, re.Pattern], delay_ms: int):
        """
        Add delay to response.

        Args:
            url_pattern: URL pattern to delay
            delay_ms: Delay in milliseconds

        Returns:
            self for chaining
        """
        import time
        
        def handler(route: Route, request: Request):
            logger.debug(f"Delaying response for: {request.url} by {delay_ms}ms")
            time.sleep(delay_ms / 1000.0)
            route.continue_()
        
        return self.route(url_pattern, handler)

    def log_requests(self, url_pattern: Union[str, re.Pattern]):
        """
        Log requests matching pattern (without modifying them).

        Args:
            url_pattern: URL pattern to log

        Returns:
            self for chaining
        """
        def handler(route: Route, request: Request):
            logger.info(f"Request: {request.method} {request.url}")
            logger.debug(f"Headers: {request.headers}")
            if request.post_data:
                logger.debug(f"Body: {request.post_data}")
            route.continue_()
        
        return self.route(url_pattern, handler)


class PlaywrightMock:
    """
    Utilities for creating mock responses.
    """

    @staticmethod
    def success_response(data: Any, status: int = 200) -> Dict[str, Any]:
        """
        Create a successful JSON response.

        Args:
            data: Response data
            status: Status code

        Returns:
            Mock response configuration
        """
        return {
            "status": status,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps(data) if not isinstance(data, str) else data
        }

    @staticmethod
    def error_response(message: str, status: int = 500, error_code: Optional[str] = None) -> Dict[str, Any]:
        """
        Create an error JSON response.

        Args:
            message: Error message
            status: Status code
            error_code: Optional error code

        Returns:
            Mock response configuration
        """
        error_data = {"error": message}
        if error_code:
            error_data["code"] = error_code
        
        return {
            "status": status,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps(error_data)
        }

    @staticmethod
    def from_file(file_path: str, content_type: str = "application/json", status: int = 200) -> Dict[str, Any]:
        """
        Create mock response from file.

        Args:
            file_path: Path to response file
            content_type: Content type
            status: Status code

        Returns:
            Mock response configuration
        """
        with open(file_path, 'rb') as f:
            body = f.read()
        
        return {
            "status": status,
            "headers": {"Content-Type": content_type},
            "body": body
        }

    @staticmethod
    def empty_response(status: int = 204) -> Dict[str, Any]:
        """
        Create empty response (no content).

        Args:
            status: Status code

        Returns:
            Mock response configuration
        """
        return {
            "status": status,
            "headers": {},
            "body": ""
        }

    @staticmethod
    def redirect_response(location: str, status: int = 302) -> Dict[str, Any]:
        """
        Create redirect response.

        Args:
            location: Redirect location URL
            status: Status code (301, 302, 307, 308)

        Returns:
            Mock response configuration
        """
        return {
            "status": status,
            "headers": {"Location": location},
            "body": ""
        }

    @staticmethod
    def paginated_response(items: List[Any], page: int = 1, per_page: int = 10, 
                          total: Optional[int] = None) -> Dict[str, Any]:
        """
        Create paginated JSON response.

        Args:
            items: All items
            page: Current page number
            per_page: Items per page
            total: Total item count (defaults to len(items))

        Returns:
            Mock response configuration
        """
        if total is None:
            total = len(items)
        
        start = (page - 1) * per_page
        end = start + per_page
        page_items = items[start:end]
        
        response_data = {
            "data": page_items,
            "pagination": {
                "page": page,
                "per_page": per_page,
                "total": total,
                "total_pages": (total + per_page - 1) // per_page
            }
        }
        
        return {
            "status": 200,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps(response_data)
        }
