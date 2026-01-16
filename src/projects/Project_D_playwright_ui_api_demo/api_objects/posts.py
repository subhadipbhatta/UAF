"""
Posts API Path Object using Playwright API
Demonstrates Playwright API path object implementation.
"""
from collab.restapi.base.base_path_playwright import BasePathPlaywright


class Posts(BasePathPlaywright):
    """
    Posts API endpoints using Playwright API.
    """
    
    def __init__(self, client):
        """
        Initialize Posts API path object.

        Args:
            client: PlaywrightAPIClient instance
        """
        # Pass the client's playwright_api_context to avoid creating new contexts
        context_manager = getattr(client, 'playwright_api_context', None)
        super().__init__(client, context_manager=context_manager)
        self.logger.info("Posts API path object initialized")
    
    def get_all_posts(self, **kwargs):
        """
        Get all posts.

        Returns:
            PlaywrightResponseValidator: Response validator
        """
        if self.base_url:
            url = self.get_full_url("/posts")
        else:
            url = self.config.environment.get("urls", "test.api.posts")
        
        self.log_request("GET", url, **kwargs)
        
        response = self.playwright_client.get(url, **kwargs)
        
        # Track in history
        self.history.format_and_push("GET", url, kwargs, response.response)
        
        self.log_response(response)
        return response
    
    def get_post_by_id(self, post_id, **kwargs):
        """
        Get post by ID.

        Args:
            post_id: Post ID

        Returns:
            PlaywrightResponseValidator: Response validator
        """
        if self.base_url:
            url = self.get_full_url(f"/posts/{post_id}")
        else:
            base_url = self.config.environment.get("urls", "test.api.posts")
            url = f"{base_url}/{post_id}"
        
        self.log_request("GET", url, **kwargs)
        
        response = self.playwright_client.get(url, **kwargs)
        
        # Track in history
        self.history.format_and_push("GET", url, kwargs, response.response)
        
        self.log_response(response)
        return response
    
    def create_post(self, **kwargs):
        """
        Create a new post.

        Returns:
            PlaywrightResponseValidator: Response validator
        """
        if self.base_url:
            url = self.get_full_url("/posts")
        else:
            url = self.config.environment.get("urls", "test.api.posts")
        
        self.log_request("POST", url, **kwargs)
        
        response = self.playwright_client.post(url, **kwargs)
        
        # Track in history
        self.history.format_and_push("POST", url, kwargs, response.response)
        
        self.log_response(response)
        return response
    
    def get_posts_by_user(self, user_id, **kwargs):
        """
        Get posts by user ID.

        Args:
            user_id: User ID

        Returns:
            PlaywrightResponseValidator: Response validator
        """
        if self.base_url:
            url = self.get_full_url("/posts")
        else:
            url = self.config.environment.get("urls", "test.api.posts")
        
        # Add user_id to params
        if 'params' not in kwargs:
            kwargs['params'] = {}
        kwargs['params']['userId'] = user_id
        
        self.log_request("GET", url, **kwargs)
        
        response = self.playwright_client.get(url, **kwargs)
        
        # Track in history
        self.history.format_and_push("GET", url, kwargs, response.response)
        
        self.log_response(response)
        return response
