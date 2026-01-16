"""
Playwright API Tests using Client Pattern
Demonstrates using the API client pattern similar to existing framework.
"""
import pytest

from collab.core.utils.logger_factory import LoggerFactory

logger = LoggerFactory.get_logger("TEST")


@pytest.fixture()
def api_client(logger, config, playwright_history, api_env, playwright_req_kwargs, playwright_api_context):
    """
    Create Playwright API client using client pattern.
    """
    from projects.Project_D_playwright_ui_api_demo.api_objects.client import PlaywrightAPIClient
    
    client = PlaywrightAPIClient(
        logger=logger,
        config=config,
        playwright_history=playwright_history,
        api_env=api_env,
        playwright_req_kwargs=playwright_req_kwargs,
        playwright_api_context=playwright_api_context
    )
    yield client


class TestPlaywrightAPIClientPattern:
    """
    Test suite demonstrating Playwright API using client pattern.
    Shows how to use path objects similar to existing framework.
    """
    
    def test_get_all_users_via_client(self, api_client, prop):
        """
        Test: Get all users using client pattern.
        """
        logger.info("=== Test: Get All Users via Client ===")
        
        # Use client's users path object
        response = api_client.users.get_all_users()
        
        # Validate response
        response.is_status_code(200)
        
        # Get data
        users = response.get_json()
        assert isinstance(users, list)
        assert len(users) > 0
        
        logger.info(f"Retrieved {len(users)} users via client pattern")
    
    def test_get_user_by_id_via_client(self, api_client):
        """
        Test: Get user by ID using client pattern.
        """
        logger.info("=== Test: Get User by ID via Client ===")
        
        user_id = 1
        response = api_client.users.get_user_by_id(user_id)
        
        # Validate response
        response.is_status_code(200)
        
        # Validate data
        user = response.get_json()
        assert user["id"] == user_id
        
        logger.info(f"Retrieved user {user['name']} via client pattern")
    
    def test_create_user_via_client(self, api_client):
        """
        Test: Create user using client pattern.
        """
        logger.info("=== Test: Create User via Client ===")
        
        # Prepare request data using client's req_kwargs
        api_client.playwright_req_kwargs.reset()
        api_client.playwright_req_kwargs.set_json({
            "name": "Client Pattern User",
            "email": "client@example.com",
            "username": "clientuser"
        })
        
        # Make request via client
        response = api_client.users.create_user(**api_client.playwright_req_kwargs.kwargs)
        
        # Validate response
        response.is_status_code(201)
        
        # Validate created user
        created_user = response.get_json()
        assert created_user["name"] == "Client Pattern User"
        
        logger.info(f"Created user via client pattern: ID {created_user.get('id', 'N/A')}")
    
    def test_get_all_posts_via_client(self, api_client):
        """
        Test: Get all posts using client pattern.
        """
        logger.info("=== Test: Get All Posts via Client ===")
        
        response = api_client.posts.get_all_posts()
        
        # Validate response
        response.is_status_code(200)
        
        # Get data
        posts = response.get_json()
        assert isinstance(posts, list)
        
        logger.info(f"Retrieved {len(posts)} posts via client pattern")
    
    def test_get_posts_by_user_via_client(self, api_client):
        """
        Test: Get posts by user using client pattern.
        """
        logger.info("=== Test: Get Posts by User via Client ===")
        
        user_id = 1
        
        # Prepare params
        api_client.playwright_req_kwargs.reset()
        api_client.playwright_req_kwargs.add_to_params("userId", user_id)
        
        response = api_client.posts.get_posts_by_user(user_id, **api_client.playwright_req_kwargs.kwargs)
        
        # Validate response
        response.is_status_code(200)
        
        # Validate posts
        posts = response.get_json()
        assert isinstance(posts, list)
        
        # Verify all posts belong to user
        for post in posts:
            assert post["userId"] == user_id
        
        logger.info(f"Retrieved {len(posts)} posts for user {user_id} via client pattern")
    
    def test_api_history_tracking(self, api_client):
        """
        Test: Verify API history tracking works.
        """
        logger.info("=== Test: API History Tracking ===")
        
        # Make multiple API calls
        api_client.users.get_all_users()
        api_client.users.get_user_by_id(1)
        api_client.posts.get_all_posts()
        
        # Check history
        history_count = api_client.playwright_history.count()
        assert history_count >= 3, f"Expected at least 3 history items, got {history_count}"
        
        # Get last request
        last_request = api_client.playwright_history.get_last()
        assert last_request is not None
        
        logger.info(f"History tracking verified: {history_count} requests tracked")
        
        # Print history summary
        api_client.playwright_history.print_last()
