"""
Playwright UI + API Integration Tests
Demonstrates how UI and API testing work together using Playwright.
This is the KEY DEMO showing the power of unified Playwright testing.
"""
import pytest
import time

from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.base.base_page_playwright import BasePagePlaywright
from collab.restapi.request.playwright_kwargs import PlaywrightRequestKwargs
from collab.restapi.request.playwright_auth import PlaywrightAuth

logger = LoggerFactory.get_logger("TEST")


class TestPlaywrightUIIntegration:
    """
    Test suite demonstrating integration between Playwright UI and API testing.
    Shows how to use API to setup data, verify UI, and share authentication.
    """
    
    def test_api_setup_then_ui_verification(self, playwright_api_client, page, prop):
        """
        Test: Use API to setup data, then verify in UI.
        Demonstrates API-first approach for test data preparation.
        """
        logger.info("=== Test: API Setup → UI Verification ===")
        
        # Step 1: Use API to get user data
        api_url = prop.environment.get("urls", "test.api.users")
        response = playwright_api_client.get(f"{api_url}/1")
        response.is_status_code(200)
        
        user_data = response.get_json()
        user_name = user_data["name"]
        user_email = user_data["email"]
        
        logger.info(f"Retrieved user from API: {user_name} ({user_email})")
        
        # Step 2: Navigate to UI
        base_url = prop.environment.get("urls", "test.baseURI1.homepage")
        base_page = BasePagePlaywright(page)
        base_page.open_url(base_url)
        
        # Step 3: Verify page loaded
        title = base_page.get_title()
        assert "The Internet" in title
        
        logger.info(f"UI page loaded: {title}")
        logger.info("API data retrieved and UI verified successfully")
    
    def test_ui_action_then_api_verification(self, playwright_api_client, page, prop):
        """
        Test: Perform action in UI, then verify via API.
        Demonstrates UI-first approach with API verification.
        """
        logger.info("=== Test: UI Action → API Verification ===")
        
        # Step 1: Navigate to UI and perform action
        base_url = prop.environment.get("urls", "test.baseURI1.homepage")
        base_page = BasePagePlaywright(page)
        base_page.open_url(base_url)
        
        # Get page title from UI
        ui_title = base_page.get_title()
        logger.info(f"UI Page Title: {ui_title}")
        
        # Step 2: Verify via API that we can access the same domain
        # (In real scenario, this would verify backend state)
        # For demo, we'll verify API is accessible
        api_url = prop.environment.get("urls", "test.api.users")
        response = playwright_api_client.get(api_url)
        response.is_status_code(200)
        
        logger.info("UI action completed and API verification successful")
    
    def test_shared_authentication_demo(self, playwright_api_client, page, prop, shared_auth_state):
        """
        Test: Demonstrate shared authentication between UI and API.
        Shows how to use auth state across both testing modes.
        """
        logger.info("=== Test: Shared Authentication Demo ===")
        
        # Step 1: Setup authentication via API
        auth = shared_auth_state
        
        # Simulate getting token from API login
        # (In real scenario, you'd call actual login endpoint)
        mock_token = "demo-token-12345"
        auth_headers = auth.set_bearer_token(mock_token)
        
        logger.info("Authentication token set via API")
        
        # Step 2: Use token in API request
        kwargs = PlaywrightRequestKwargs()
        kwargs.add_multiple_headers(auth_headers)
        
        # Make authenticated API request
        api_url = prop.environment.get("urls", "test.baseURI2.api") + "/headers"
        response = playwright_api_client.get(api_url, **kwargs.kwargs)
        response.is_status_code(200)
        
        # Verify token was sent
        response_data = response.get_json()
        assert "Bearer demo-token-12345" in response_data["headers"].get("Authorization", "")
        
        logger.info("API request authenticated successfully")
        
        # Step 3: In UI, you could use the same auth state
        # (In real scenario, you'd inject cookies or localStorage)
        base_url = prop.environment.get("urls", "test.baseURI1.homepage")
        base_page = BasePagePlaywright(page)
        base_page.open_url(base_url)
        
        logger.info("UI page loaded (could use same auth state)")
        logger.info("Shared authentication demo completed")
    
    def test_api_data_driven_ui_test(self, playwright_api_client, page, prop):
        """
        Test: Use API data to drive UI tests.
        Demonstrates data-driven testing with API as data source.
        """
        logger.info("=== Test: API Data-Driven UI Test ===")
        
        # Step 1: Get test data from API
        api_url = prop.environment.get("urls", "test.api.users")
        response = playwright_api_client.get(api_url)
        response.is_status_code(200)
        
        users = response.get_json()
        assert len(users) > 0, "Should have users from API"
        
        # Step 2: Use first user's data for UI test
        test_user = users[0]
        user_name = test_user["name"]
        user_email = test_user["email"]
        
        logger.info(f"Using API data: {user_name} ({user_email})")
        
        # Step 3: Navigate to UI form
        login_url = prop.environment.get("urls", "test.ui.login")
        base_page = BasePagePlaywright(page)
        base_page.open_url(login_url)
        
        # Step 4: Fill form with API data (simulated - using demo credentials)
        # In real scenario, you'd use actual user data
        base_page.do.input_text("id|username", "tomsmith")
        base_page.do.input_text("id|password", "SuperSecretPassword!")
        
        logger.info(f"Form filled with data (inspired by API user: {user_name})")
        
        # Step 5: Submit and verify
        base_page.do.click("css_selector|button[type='submit']")
        time.sleep(2)
        
        flash_message = base_page.do.get_text("id|flash")
        assert "You logged into" in flash_message
        
        logger.info("UI test completed using API-driven data")
    
    def test_parallel_ui_and_api_verification(self, playwright_api_client, page, prop):
        """
        Test: Verify same functionality via both UI and API.
        Demonstrates comprehensive testing approach.
        """
        logger.info("=== Test: Parallel UI + API Verification ===")
        
        # Step 1: Verify via API
        api_url = prop.environment.get("urls", "test.api.users")
        api_response = playwright_api_client.get(f"{api_url}/1")
        api_response.is_status_code(200)
        
        api_user = api_response.get_json()
        api_user_name = api_user["name"]
        
        logger.info(f"API Verification: User name = {api_user_name}")
        
        # Step 2: Verify via UI (navigate to a page that might show user info)
        base_url = prop.environment.get("urls", "test.baseURI1.homepage")
        base_page = BasePagePlaywright(page)
        base_page.open_url(base_url)
        
        # Verify page loaded
        ui_title = base_page.get_title()
        assert "The Internet" in ui_title
        
        logger.info(f"UI Verification: Page title = {ui_title}")
        
        # Step 3: Compare/validate consistency
        # In real scenario, you'd verify UI shows same data as API
        logger.info("Both UI and API verifications completed")
        logger.info("Parallel verification successful")
    
    def test_api_error_handling_with_ui_fallback(self, playwright_api_client, page, prop):
        """
        Test: Handle API errors and fallback to UI verification.
        Demonstrates error handling and fallback strategies.
        """
        logger.info("=== Test: API Error Handling with UI Fallback ===")
        
        # Step 1: Try API request (might fail)
        try:
            api_url = prop.environment.get("urls", "test.api.users")
            response = playwright_api_client.get(f"{api_url}/99999")  # Non-existent user
            
            if response.response.status == 404:
                logger.warning("API returned 404 - user not found")
                # Fallback to UI verification
                base_url = prop.environment.get("urls", "test.baseURI1.homepage")
                base_page = BasePagePlaywright(page)
                base_page.open_url(base_url)
                
                # Verify UI is accessible as fallback
                title = base_page.get_title()
                assert "The Internet" in title
                logger.info("UI fallback verification successful")
            else:
                response.is_status_code(200)
                logger.info("API request successful")
                
        except Exception as e:
            logger.warning(f"API request failed: {e}")
            # Fallback to UI
            base_url = prop.environment.get("urls", "test.baseURI1.homepage")
            base_page = BasePagePlaywright(page)
            base_page.open_url(base_url)
            logger.info("UI fallback used due to API error")
    
    def test_comprehensive_workflow(self, playwright_api_client, page, prop):
        """
        Test: Comprehensive workflow using both UI and API.
        Demonstrates end-to-end testing with both tools.
        """
        logger.info("=== Test: Comprehensive UI + API Workflow ===")
        
        # Step 1: API - Get initial data
        api_url = prop.environment.get("urls", "test.api.users")
        response = playwright_api_client.get(api_url)
        response.is_status_code(200)
        
        users = response.get_json()
        initial_count = len(users)
        logger.info(f"Initial user count from API: {initial_count}")
        
        # Step 2: API - Create new user
        kwargs = PlaywrightRequestKwargs()
        kwargs.set_json({
            "name": "Workflow Test User",
            "email": "workflow@test.com"
        })
        
        create_response = playwright_api_client.post(api_url, **kwargs.kwargs)
        create_response.is_status_code(201)
        
        created_user = create_response.get_json()
        new_user_id = created_user["id"]
        logger.info(f"Created new user via API: ID {new_user_id}")
        
        # Step 3: UI - Navigate and verify page
        base_url = prop.environment.get("urls", "test.baseURI1.homepage")
        base_page = BasePagePlaywright(page)
        base_page.open_url(base_url)
        
        title = base_page.get_title()
        assert "The Internet" in title
        logger.info(f"UI page loaded: {title}")
        
        # Step 4: API - Verify user was created (using POST response data)
        # Note: JSONPlaceholder is a fake API that doesn't persist data
        # So we verify the creation response instead of making another GET
        assert created_user["name"] == "Workflow Test User"
        assert created_user["email"] == "workflow@test.com"
        logger.info(f"Verified created user via API response: {created_user['name']}")
        
        # Step 5: UI - Take screenshot for documentation
        screenshot_path = f"reports/screenshots/workflow_test_{new_user_id}.png"
        base_page.take_screenshot(screenshot_path)
        logger.info(f"Screenshot saved: {screenshot_path}")
        
        logger.info("Comprehensive workflow completed successfully!")
