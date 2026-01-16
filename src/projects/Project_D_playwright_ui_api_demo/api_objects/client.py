"""
Playwright API Client for Demo Project
Demonstrates Playwright API client setup with path objects.
"""
from collab.core.utils.logger_factory import LoggerFactory
from collab.restapi.request.playwright_wrapper import PlaywrightAPIContext
from collab.restapi.request.playwright_kwargs import PlaywrightRequestKwargs
from collab.restapi.response.playwright_response_history import PlaywrightHistory
from collab.restapi.request.request_env import RequestEnv
from .users import Users
from .posts import Posts


class PlaywrightAPIClient:
    """
    Client for Playwright API testing.
    Provides access to all API path objects.
    """
    
    def __init__(self, logger, config, playwright_history, api_env, playwright_req_kwargs, playwright_api_context):
        """
        Initialize Playwright API client.

        Args:
            logger: Logger instance
            config: ConfigReader instance
            playwright_history: PlaywrightHistory instance
            api_env: RequestEnv instance
            playwright_req_kwargs: PlaywrightRequestKwargs instance
            playwright_api_context: PlaywrightAPIContext instance
        """
        self.logger = logger
        self.config = config
        self.playwright_history = playwright_history
        self.env = api_env
        self.playwright_req_kwargs = playwright_req_kwargs
        self.playwright_api_context = playwright_api_context
        
        # Set base URL for API context if available
        try:
            api_base_url = config.environment.get("urls", "test.baseURI3.jsonplaceholder")
            # Update context with base URL if not already set
            if api_base_url and not playwright_api_context.default_context:
                playwright_api_context.initialize(base_url=api_base_url)
        except:
            pass
        
        # Initialize path objects
        self.users = Users(self)
        self.posts = Posts(self)
        
        self.logger.info("PlaywrightAPIClient initialized")
