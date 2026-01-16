"""
Playwright API Authentication and Session Management
Provides utilities for handling authentication, cookies, and session persistence.
"""
import json
import base64
from typing import Dict, Any, Optional, List
from pathlib import Path

from collab.core.utils.logger_factory import LoggerFactory
from collab.restapi.exceptions.playwright_exceptions import PlaywrightAuthException

logger = LoggerFactory.get_logger()


class PlaywrightAuth:
    """
    Authentication helper for Playwright API.
    Manages tokens, cookies, storage state, and authentication flows.
    """

    def __init__(self, context_manager=None):
        """
        Initialize authentication helper.

        Args:
            context_manager: Optional PlaywrightAPIContext manager
        """
        self.context_manager = context_manager
        self.storage_state: Dict[str, Any] = {"cookies": [], "origins": []}
        self.tokens: Dict[str, str] = {}

    def set_bearer_token(self, token: str, header_name: str = "Authorization"):
        """
        Set bearer token for authentication.

        Args:
            token: Bearer token string
            header_name: Header name (default: Authorization)

        Returns:
            Dictionary with auth header
        """
        if not token.startswith("Bearer "):
            token = f"Bearer {token}"
        
        self.tokens[header_name] = token
        logger.info("Bearer token set")
        
        return {header_name: token}

    def set_api_key(self, api_key: str, header_name: str = "X-API-Key"):
        """
        Set API key for authentication.

        Args:
            api_key: API key string
            header_name: Header name for API key

        Returns:
            Dictionary with auth header
        """
        self.tokens[header_name] = api_key
        logger.info(f"API key set in header: {header_name}")
        
        return {header_name: api_key}

    @staticmethod
    def create_basic_auth_header(username: str, password: str) -> Dict[str, str]:
        """
        Create Basic authentication header.

        Args:
            username: Username
            password: Password

        Returns:
            Dictionary with Basic auth header
        """
        credentials = f"{username}:{password}"
        encoded = base64.b64encode(credentials.encode()).decode()
        auth_header = f"Basic {encoded}"
        
        logger.info(f"Created Basic auth header for user: {username}")
        
        return {"Authorization": auth_header}

    def add_cookie(self, name: str, value: str, 
                   domain: str = "localhost",
                   path: str = "/",
                   secure: bool = False,
                   http_only: bool = False,
                   same_site: str = "Lax",
                   expires: Optional[float] = None):
        """
        Add cookie to storage state.

        Args:
            name: Cookie name
            value: Cookie value
            domain: Cookie domain
            path: Cookie path
            secure: Secure flag
            http_only: HttpOnly flag
            same_site: SameSite attribute (Strict, Lax, None)
            expires: Expiration timestamp

        Returns:
            self for chaining
        """
        cookie = {
            "name": name,
            "value": value,
            "domain": domain,
            "path": path,
            "secure": secure,
            "httpOnly": http_only,
            "sameSite": same_site
        }
        
        if expires is not None:
            cookie["expires"] = expires
        
        self.storage_state["cookies"].append(cookie)
        logger.debug(f"Added cookie: {name} for domain: {domain}")
        
        return self

    def add_multiple_cookies(self, cookies: List[Dict[str, Any]]):
        """
        Add multiple cookies to storage state.

        Args:
            cookies: List of cookie dictionaries

        Returns:
            self for chaining
        """
        for cookie in cookies:
            self.storage_state["cookies"].append(cookie)
        
        logger.info(f"Added {len(cookies)} cookies to storage state")
        
        return self

    def clear_cookies(self):
        """
        Clear all cookies from storage state.

        Returns:
            self for chaining
        """
        self.storage_state["cookies"].clear()
        logger.info("Cleared all cookies")
        
        return self

    def get_cookies(self) -> List[Dict[str, Any]]:
        """
        Get all cookies from storage state.

        Returns:
            List of cookie dictionaries
        """
        return self.storage_state["cookies"]

    def save_storage_state(self, file_path: str):
        """
        Save storage state to file.

        Args:
            file_path: Path to save storage state

        Raises:
            PlaywrightAuthException: If save fails
        """
        try:
            # Create directory if needed
            directory = Path(file_path).parent
            if directory and not directory.exists():
                directory.mkdir(parents=True)
                logger.debug(f"Created directory: {directory}")
            
            # Save storage state
            with open(file_path, 'w') as f:
                json.dump(self.storage_state, f, indent=2)
            
            logger.info(f"Saved storage state to: {file_path}")
            
        except Exception as e:
            logger.error(f"Failed to save storage state: {e}", exc_info=True)
            raise PlaywrightAuthException(f"Failed to save storage state: {e}")

    def load_storage_state(self, file_path: str):
        """
        Load storage state from file.

        Args:
            file_path: Path to storage state file

        Returns:
            self for chaining

        Raises:
            PlaywrightAuthException: If load fails
        """
        try:
            if not Path(file_path).exists():
                raise PlaywrightAuthException(f"Storage state file not found: {file_path}")
            
            with open(file_path, 'r') as f:
                self.storage_state = json.load(f)
            
            logger.info(f"Loaded storage state from: {file_path}")
            logger.debug(f"Loaded {len(self.storage_state.get('cookies', []))} cookies")
            
            return self
            
        except PlaywrightAuthException:
            raise
        except Exception as e:
            logger.error(f"Failed to load storage state: {e}", exc_info=True)
            raise PlaywrightAuthException(f"Failed to load storage state: {e}")

    def set_storage_state(self, storage_state: Dict[str, Any]):
        """
        Set storage state directly.

        Args:
            storage_state: Storage state dictionary

        Returns:
            self for chaining
        """
        self.storage_state = storage_state
        logger.info("Storage state set directly")
        
        return self

    def get_storage_state(self) -> Dict[str, Any]:
        """
        Get current storage state.

        Returns:
            Storage state dictionary
        """
        return self.storage_state

    def extract_storage_from_context(self, context):
        """
        Extract storage state from Playwright context.

        Args:
            context: Playwright BrowserContext or APIRequestContext

        Returns:
            self for chaining

        Raises:
            PlaywrightAuthException: If extraction fails
        """
        try:
            # For BrowserContext
            if hasattr(context, 'storage_state'):
                self.storage_state = context.storage_state()
                logger.info("Extracted storage state from browser context")
            # For APIRequestContext
            elif hasattr(context, 'storage_state'):
                self.storage_state = context.storage_state()
                logger.info("Extracted storage state from API context")
            else:
                logger.warning("Context doesn't support storage state extraction")
            
            return self
            
        except Exception as e:
            logger.error(f"Failed to extract storage state: {e}", exc_info=True)
            raise PlaywrightAuthException(f"Failed to extract storage state: {e}")

    def apply_storage_to_context(self, context):
        """
        Apply storage state to Playwright context.

        Args:
            context: Playwright BrowserContext or APIRequestContext

        Returns:
            self for chaining

        Raises:
            PlaywrightAuthException: If application fails
        """
        try:
            # For APIRequestContext, cookies can be set via headers
            # For BrowserContext, this would need to be done at context creation
            logger.info("Storage state ready to be applied via context options")
            logger.debug("Note: Storage state should be passed during context creation")
            
            return self
            
        except Exception as e:
            logger.error(f"Failed to apply storage state: {e}", exc_info=True)
            raise PlaywrightAuthException(f"Failed to apply storage state: {e}")

    def create_session_header(self, session_id: str, header_name: str = "X-Session-ID"):
        """
        Create session header.

        Args:
            session_id: Session ID
            header_name: Header name for session

        Returns:
            Dictionary with session header
        """
        self.tokens[header_name] = session_id
        logger.info(f"Created session header: {header_name}")
        
        return {header_name: session_id}

    def get_auth_headers(self) -> Dict[str, str]:
        """
        Get all authentication headers.

        Returns:
            Dictionary of all auth headers
        """
        return self.tokens.copy()

    def clear_auth(self):
        """
        Clear all authentication data.

        Returns:
            self for chaining
        """
        self.tokens.clear()
        self.storage_state = {"cookies": [], "origins": []}
        logger.info("Cleared all authentication data")
        
        return self

    @staticmethod
    def create_oauth_header(access_token: str, token_type: str = "Bearer") -> Dict[str, str]:
        """
        Create OAuth authentication header.

        Args:
            access_token: OAuth access token
            token_type: Token type (Bearer, etc.)

        Returns:
            Dictionary with OAuth header
        """
        auth_header = f"{token_type} {access_token}"
        logger.info("Created OAuth header")
        
        return {"Authorization": auth_header}

    def perform_login(self, login_url: str, credentials: Dict[str, str], 
                     client, save_state: bool = True) -> Any:
        """
        Perform login and save authentication state.

        Args:
            login_url: Login endpoint URL
            credentials: Login credentials (username, password, etc.)
            client: Playwright API client/wrapper
            save_state: Whether to save storage state

        Returns:
            Login response

        Raises:
            PlaywrightAuthException: If login fails
        """
        try:
            logger.info(f"Performing login to: {login_url}")
            
            # Perform login request
            response = client.post(login_url, json=credentials)
            
            # Check if login was successful
            if not response.is_ok():
                raise PlaywrightAuthException(
                    f"Login failed with status: {response.response.status}",
                    auth_type="login"
                )
            
            # Extract token from response if available
            try:
                response_data = response.get_json()
                if 'access_token' in response_data:
                    self.set_bearer_token(response_data['access_token'])
                    logger.info("Extracted and saved access token")
                elif 'token' in response_data:
                    self.set_bearer_token(response_data['token'])
                    logger.info("Extracted and saved token")
            except:
                logger.debug("No token found in response JSON")
            
            logger.info("Login successful")
            return response
            
        except PlaywrightAuthException:
            raise
        except Exception as e:
            logger.error(f"Login failed: {e}", exc_info=True)
            raise PlaywrightAuthException(f"Login failed: {e}", auth_type="login")

    def __repr__(self) -> str:
        """String representation."""
        cookie_count = len(self.storage_state.get("cookies", []))
        token_count = len(self.tokens)
        return f"PlaywrightAuth(cookies={cookie_count}, tokens={token_count})"
