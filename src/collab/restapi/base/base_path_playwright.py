"""
Base Path for Playwright API Testing
Provides base class for Playwright API path objects with integrated context and utilities.
"""
from typing import Optional
from collab.restapi.request.playwright_wrapper import PlaywrightAPIWrapper, PlaywrightAPIContext
from collab.restapi.request.playwright_kwargs import PlaywrightRequestKwargs
from collab.restapi.response.playwright_response_history import PlaywrightHistory
from collab.core.utils.logger_factory import LoggerFactory

logger = LoggerFactory.get_logger()


class BasePathPlaywright:
    """
    Base class for Playwright API path objects.
    Provides integration with client architecture and common utilities.
    """

    def __init__(self, client, context_manager: Optional[PlaywrightAPIContext] = None):
        """
        Initialize base path with client and optional context manager.

        Args:
            client: Client object containing config, logger, env, etc.
            context_manager: Optional PlaywrightAPIContext manager
        """
        # Initialize Playwright API wrapper
        if context_manager:
            self.playwright_client = PlaywrightAPIWrapper(context_manager=context_manager)
        else:
            # Create a new context manager
            self.context_manager = PlaywrightAPIContext()
            self.playwright_client = PlaywrightAPIWrapper(context_manager=self.context_manager)
        
        # Store client reference
        self.client = client
        
        # Initialize logger
        if hasattr(client, "logger"):
            self.logger = client.logger
        else:
            self.logger = logger
            logger.warning("Unable to find logger object on passed client, using default")
        
        # Initialize config
        if hasattr(client, "config"):
            self.config = client.config
            try:
                # Try to get base_url from config, fallback to None
                self.base_url = self.config.environment.get("urls", "base_url")
                if not self.base_url:
                    # Try alternative config keys
                    try:
                        self.base_url = self.config.environment.get("urls", "test.baseURI2.api")
                    except:
                        self.base_url = None
            except:
                self.base_url = None
                logger.debug("base_url not set in config, will use full URLs")
        else:
            self.config = None
            self.base_url = None
            logger.warning("Unable to find config object on passed client")
        
        # Initialize environment
        if hasattr(client, "env"):
            self.env = client.env
        else:
            self.env = None
            logger.warning("Unable to find env object on passed client")
        
        # Initialize history
        if hasattr(client, "playwright_history"):
            self.history = client.playwright_history
        else:
            # Use class-level history if client doesn't have instance
            self.history = PlaywrightHistory
            logger.debug("Using class-level Playwright history")
        
        # Initialize request kwargs
        if hasattr(client, "playwright_req_kwargs"):
            self.req_kwargs = client.playwright_req_kwargs
        else:
            # Create new instance
            self.req_kwargs = PlaywrightRequestKwargs()
            logger.debug("Created new PlaywrightRequestKwargs instance")
        
        self.logger.info("BasePathPlaywright initialized")

    def set_base_url(self, base_url: str):
        """
        Set base URL for API requests.

        Args:
            base_url: Base URL string

        Returns:
            self for chaining
        """
        self.base_url = base_url
        self.logger.debug(f"Base URL set to: {base_url}")
        return self

    def get_full_url(self, path: str) -> str:
        """
        Construct full URL from base URL and path.

        Args:
            path: API path (can be absolute or relative)

        Returns:
            Full URL string
        """
        if path.startswith('http://') or path.startswith('https://'):
            return path
        
        if self.base_url:
            # Remove trailing slash from base_url and leading slash from path
            base = self.base_url.rstrip('/')
            path = path.lstrip('/')
            return f"{base}/{path}"
        
        return path

    def log_request(self, method: str, url: str, **kwargs):
        """
        Log request details.

        Args:
            method: HTTP method
            url: Request URL
            **kwargs: Request parameters
        """
        self.logger.debug(f"Playwright API Request: {method} {url}")
        if kwargs.get('headers'):
            self.logger.debug(f"Headers: {kwargs['headers']}")
        if kwargs.get('params'):
            self.logger.debug(f"Params: {kwargs['params']}")

    def log_response(self, response):
        """
        Log response details.

        Args:
            response: Playwright APIResponse or ResponseValidator
        """
        if hasattr(response, 'response'):
            # It's a validator
            resp = response.response
        else:
            resp = response
        
        self.logger.debug(f"Response Status: {resp.status}")
        self.logger.debug(f"Response URL: {resp.url}")

    def dispose(self):
        """Dispose Playwright API context."""
        if hasattr(self, 'context_manager') and self.context_manager:
            self.context_manager.dispose()
            self.logger.info("Playwright API context disposed")

    def __enter__(self):
        """Context manager entry."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.dispose()

    def __del__(self):
        """Cleanup on deletion."""
        try:
            if hasattr(self, 'playwright_client') and self.playwright_client:
                self.playwright_client.dispose()
        except:
            pass
