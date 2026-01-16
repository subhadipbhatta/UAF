"""
Playwright API Only Tests
Demonstrates pure API testing using Playwright API capabilities.
"""
import pytest

from collab.core.utils.logger_factory import LoggerFactory
from collab.restapi.request.playwright_kwargs import PlaywrightRequestKwargs

logger = LoggerFactory.get_logger("TEST")


class TestPlaywrightAPIOnly:
    """
    Test suite demonstrating Playwright API testing capabilities.
    Uses JSONPlaceholder API (https://jsonplaceholder.typicode.com) for demo.
    """
    
    def test_get_all_users(self, playwright_api_client, prop):
        """
        Test: Get all users via API.
        Demonstrates basic GET request with Playwright API.
        """
        logger.info("=== Test: Get All Users ===")
        
        api_url = prop.environment.get("urls", "test.api.users")
        
        # Make API request
        response = playwright_api_client.get(api_url)
        
        # Validate response
        response.is_status_code(200)
        response.validate_content_type("application/json")
        
        # Get and validate JSON data
        users = response.get_json()
        assert isinstance(users, list), "Response should be a list"
        assert len(users) > 0, "Should have at least one user"
        
        # Validate user structure
        first_user = users[0]
        assert "id" in first_user
        assert "name" in first_user
        assert "email" in first_user
        
        logger.info(f"Successfully retrieved {len(users)} users")
        logger.info(f"First user: {first_user['name']} ({first_user['email']})")
    
    def test_get_user_by_id(self, playwright_api_client, prop):
        """
        Test: Get specific user by ID.
        Demonstrates GET request with path parameter.
        """
        logger.info("=== Test: Get User by ID ===")
        
        api_url = prop.environment.get("urls", "test.api.users")
        user_id = 1
        
        # Make API request
        response = playwright_api_client.get(f"{api_url}/{user_id}")
        
        # Validate response
        response.is_status_code(200)
        
        # Validate JSON structure using JSONPath
        user = response.get_json()
        assert user["id"] == user_id
        
        # Use JSONPath validator
        response.json_validator.validate_node_with_jsonpath("$.id", user_id)
        response.json_validator.validate_node_in_response_body("name")
        response.json_validator.validate_node_in_response_body("email")
        
        logger.info(f"Retrieved user: {user['name']} (ID: {user['id']})")
    
    def test_create_user(self, playwright_api_client, prop):
        """
        Test: Create a new user via API.
        Demonstrates POST request with JSON body.
        """
        logger.info("=== Test: Create User ===")
        
        api_url = prop.environment.get("urls", "test.api.users")
        
        # Prepare request data
        kwargs = PlaywrightRequestKwargs()
        kwargs.set_json({
            "name": "Demo User",
            "username": "demouser",
            "email": "demo@example.com",
            "phone": "123-456-7890",
            "website": "demo.com"
        })
        
        # Make API request
        response = playwright_api_client.post(api_url, **kwargs.kwargs)
        
        # Validate response
        response.is_status_code(201)  # Created
        
        # Validate created user data
        created_user = response.get_json()
        assert created_user["name"] == "Demo User"
        assert created_user["email"] == "demo@example.com"
        assert "id" in created_user
        
        logger.info(f"Created user with ID: {created_user['id']}")
    
    def test_update_user(self, playwright_api_client, prop):
        """
        Test: Update user via API.
        Demonstrates PUT request with JSON body.
        """
        logger.info("=== Test: Update User ===")
        
        api_url = prop.environment.get("urls", "test.api.users")
        user_id = 1
        
        # Prepare update data
        kwargs = PlaywrightRequestKwargs()
        kwargs.set_json({
            "name": "Updated User",
            "email": "updated@example.com"
        })
        
        # Make API request
        response = playwright_api_client.put(f"{api_url}/{user_id}", **kwargs.kwargs)
        
        # Validate response
        response.is_status_code(200)
        
        # Validate updated data
        updated_user = response.get_json()
        assert updated_user["name"] == "Updated User"
        assert updated_user["email"] == "updated@example.com"
        
        logger.info(f"Updated user ID {user_id}")
    
    def test_delete_user(self, playwright_api_client, prop):
        """
        Test: Delete user via API.
        Demonstrates DELETE request.
        """
        logger.info("=== Test: Delete User ===")
        
        api_url = prop.environment.get("urls", "test.api.users")
        user_id = 1
        
        # Make API request
        response = playwright_api_client.delete(f"{api_url}/{user_id}")
        
        # Validate response (JSONPlaceholder returns 200 for delete)
        response.is_status_code(200)
        
        logger.info(f"Deleted user ID {user_id}")
    
    def test_get_posts_by_user(self, playwright_api_client, prop):
        """
        Test: Get posts filtered by user ID.
        Demonstrates GET request with query parameters.
        """
        logger.info("=== Test: Get Posts by User ===")
        
        api_url = prop.environment.get("urls", "test.api.posts")
        user_id = 1
        
        # Prepare query parameters
        kwargs = PlaywrightRequestKwargs()
        kwargs.add_to_params("userId", user_id)
        
        # Make API request
        response = playwright_api_client.get(api_url, **kwargs.kwargs)
        
        # Validate response
        response.is_status_code(200)
        
        # Validate posts
        posts = response.get_json()
        assert isinstance(posts, list)
        
        # Verify all posts belong to the user
        for post in posts:
            assert post["userId"] == user_id
        
        logger.info(f"Retrieved {len(posts)} posts for user ID {user_id}")
    
    def test_api_with_headers(self, playwright_api_client, prop):
        """
        Test: API request with custom headers.
        Demonstrates header management.
        """
        logger.info("=== Test: API with Custom Headers ===")
        
        api_url = prop.environment.get("urls", "test.baseURI2.api") + "/headers"
        
        # Prepare headers
        kwargs = PlaywrightRequestKwargs()
        kwargs.add_to_headers("X-Custom-Header", "Demo-Value")
        kwargs.add_to_headers("X-Request-ID", "test-123")
        
        # Make API request
        response = playwright_api_client.get(api_url, **kwargs.kwargs)
        
        # Validate response
        response.is_status_code(200)
        
        # Verify headers were sent (httpbin echoes headers)
        response_data = response.get_json()
        assert response_data["headers"]["X-Custom-Header"] == "Demo-Value"
        
        logger.info("Custom headers sent and verified")
    
    def test_api_response_validation(self, playwright_api_client, prop):
        """
        Test: Comprehensive response validation.
        Demonstrates various validation methods.
        """
        logger.info("=== Test: Response Validation ===")
        
        api_url = prop.environment.get("urls", "test.api.users")
        
        # Make API request
        response = playwright_api_client.get(f"{api_url}/1")
        
        # Multiple validation methods
        response.is_status_code(200)
        response.is_ok()  # Check if 2xx
        
        # Validate content type (case-insensitive check)
        headers = response.get_headers()
        content_type_header = None
        for key in headers.keys():
            if key.lower() == "content-type":
                content_type_header = headers[key]
                break
        
        if content_type_header:
            assert "json" in content_type_header.lower(), "Content should be JSON"
        
        # Validate JSON structure
        
        # JSON validation
        user = response.get_json()
        response.json_validator.validate_node_in_response_body("id", 1)
        response.json_validator.validate_node_with_jsonpath("$.name", user["name"])
        
        logger.info("All validations passed")
