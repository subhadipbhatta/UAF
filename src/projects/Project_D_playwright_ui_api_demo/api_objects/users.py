"""
Users API Path Object using Playwright API
Demonstrates Playwright API path object implementation.
"""
from collab.restapi.base.base_path_playwright import BasePathPlaywright


class Users(BasePathPlaywright):
    """
    Users API endpoints using Playwright API.
    """
    
    def __init__(self, client):
        """
        Initialize Users API path object.

        Args:
            client: PlaywrightAPIClient instance
        """
        # Pass the client's playwright_api_context to avoid creating new contexts
        context_manager = getattr(client, 'playwright_api_context', None)
        super().__init__(client, context_manager=context_manager)
        self.logger.info("Users API path object initialized")
    
    def get_all_users(self, **kwargs):
        """
        Get all users.

        Returns:
            PlaywrightResponseValidator: Response validator
        """
        # Use full URL from config if base_url not set
        if self.base_url:
            url = self.get_full_url("/users")
        else:
            # Fallback to config URL
            url = self.config.environment.get("urls", "test.api.users")
        
        self.log_request("GET", url, **kwargs)
        
        response = self.playwright_client.get(url, **kwargs)
        
        # Track in history
        self.history.format_and_push("GET", url, kwargs, response.response)
        
        self.log_response(response)
        return response
    
    def get_user_by_id(self, user_id, **kwargs):
        """
        Get user by ID.

        Args:
            user_id: User ID

        Returns:
            PlaywrightResponseValidator: Response validator
        """
        if self.base_url:
            url = self.get_full_url(f"/users/{user_id}")
        else:
            base_url = self.config.environment.get("urls", "test.api.users")
            url = f"{base_url}/{user_id}"
        
        self.log_request("GET", url, **kwargs)
        
        response = self.playwright_client.get(url, **kwargs)
        
        # Track in history
        self.history.format_and_push("GET", url, kwargs, response.response)
        
        self.log_response(response)
        return response
    
    def create_user(self, **kwargs):
        """
        Create a new user.

        Returns:
            PlaywrightResponseValidator: Response validator
        """
        if self.base_url:
            url = self.get_full_url("/users")
        else:
            url = self.config.environment.get("urls", "test.api.users")
        
        self.log_request("POST", url, **kwargs)
        
        response = self.playwright_client.post(url, **kwargs)
        
        # Track in history
        self.history.format_and_push("POST", url, kwargs, response.response)
        
        self.log_response(response)
        return response
    
    def update_user(self, user_id, **kwargs):
        """
        Update user by ID.

        Args:
            user_id: User ID

        Returns:
            PlaywrightResponseValidator: Response validator
        """
        if self.base_url:
            url = self.get_full_url(f"/users/{user_id}")
        else:
            base_url = self.config.environment.get("urls", "test.api.users")
            url = f"{base_url}/{user_id}"
        
        self.log_request("PUT", url, **kwargs)
        
        response = self.playwright_client.put(url, **kwargs)
        
        # Track in history
        self.history.format_and_push("PUT", url, kwargs, response.response)
        
        self.log_response(response)
        return response
    
    def delete_user(self, user_id, **kwargs):
        """
        Delete user by ID.

        Args:
            user_id: User ID

        Returns:
            PlaywrightResponseValidator: Response validator
        """
        if self.base_url:
            url = self.get_full_url(f"/users/{user_id}")
        else:
            base_url = self.config.environment.get("urls", "test.api.users")
            url = f"{base_url}/{user_id}"
        
        self.log_request("DELETE", url, **kwargs)
        
        response = self.playwright_client.delete(url, **kwargs)
        
        # Track in history
        self.history.format_and_push("DELETE", url, kwargs, response.response)
        
        self.log_response(response)
        return response
