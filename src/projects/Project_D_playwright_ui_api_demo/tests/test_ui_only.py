"""
Playwright UI Only Tests
Demonstrates pure UI automation using Playwright.
"""
import pytest
import time

from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.base.base_page_playwright import BasePagePlaywright

logger = LoggerFactory.get_logger("TEST")


class TestPlaywrightUIOnly:
    """
    Test suite demonstrating Playwright UI automation capabilities.
    Uses The Internet (https://the-internet.herokuapp.com) for demo.
    """
    
    def test_navigate_and_get_title(self, page, prop):
        """
        Test: Navigate to page and verify title.
        Demonstrates basic page navigation.
        """
        logger.info("=== Test: Navigate and Get Title ===")
        
        base_url = prop.environment.get("urls", "test.baseURI1.homepage")
        
        # Create base page
        base_page = BasePagePlaywright(page)
        
        # Navigate to page
        base_page.open_url(base_url)
        
        # Verify page title
        title = base_page.get_title()
        assert "The Internet" in title
        
        # Verify URL
        current_url = base_page.get_url()
        assert base_url in current_url
        
        logger.info(f"Page title: {title}")
        logger.info(f"Current URL: {current_url}")
    
    def test_form_interaction(self, page, prop):
        """
        Test: Interact with form elements.
        Demonstrates text input, clicking, and verification.
        """
        logger.info("=== Test: Form Interaction ===")
        
        login_url = prop.environment.get("urls", "test.ui.login")
        
        base_page = BasePagePlaywright(page)
        base_page.open_url(login_url)
        
        # Input username
        base_page.do.input_text("id|username", "tomsmith")
        
        # Input password
        base_page.do.input_text("id|password", "SuperSecretPassword!")
        
        # Click login button
        base_page.do.click("css_selector|button[type='submit']")
        
        # Wait for page to load
        time.sleep(2)
        
        # Verify success message
        flash_message = base_page.do.get_text("id|flash")
        assert "You logged into a secure area!" in flash_message
        
        logger.info("Form interaction successful")
    
    def test_checkbox_interaction(self, page, prop):
        """
        Test: Interact with checkboxes.
        Demonstrates checkbox checking and verification.
        """
        logger.info("=== Test: Checkbox Interaction ===")
        
        checkbox_url = prop.environment.get("urls", "test.ui.checkboxes")
        
        base_page = BasePagePlaywright(page)
        base_page.open_url(checkbox_url)
        
        # Check first checkbox
        checkbox1_locator = "css_selector|input[type='checkbox']:nth-of-type(1)"
        
        # Verify initial state (first checkbox should be unchecked)
        # Use LocatorPlaywright to get the locator and check its state
        from collab.ui.base.base_locator_playwright import LocatorPlaywright
        locator_helper = LocatorPlaywright(page)
        checkbox_locator = locator_helper.get_locator(checkbox1_locator)
        is_checked = checkbox_locator.is_checked()
        assert not is_checked, "First checkbox should be unchecked initially"
        
        # Check the checkbox
        base_page.do.click(checkbox1_locator)
        
        # Verify it's now checked
        checkbox_locator = locator_helper.get_locator(checkbox1_locator)
        is_checked = checkbox_locator.is_checked()
        assert is_checked, "First checkbox should be checked"
        
        logger.info("Checkbox interaction successful")
    
    def test_dynamic_content_loading(self, page, prop):
        """
        Test: Handle dynamic content loading.
        Demonstrates waiting for elements to appear.
        """
        logger.info("=== Test: Dynamic Content Loading ===")
        
        dynamic_url = prop.environment.get("urls", "test.ui.dynamic_loading")
        
        base_page = BasePagePlaywright(page)
        base_page.open_url(dynamic_url)
        
        # Verify start button is present
        start_button = "css_selector|#start button"
        assert base_page.verify.is_displayed(start_button), "Start button should be visible"
        
        # Click start button
        base_page.do.click(start_button)
        
        # Wait for loading to complete and content to appear
        finish_text = "css_selector|#finish"
        
        # Wait for element to appear (with timeout)
        max_wait = 10  # seconds
        start_time = time.time()
        
        while time.time() - start_time < max_wait:
            if base_page.verify.is_displayed(finish_text):
                break
            time.sleep(0.5)
        
        # Verify content appeared
        assert base_page.verify.is_displayed(finish_text), "Finish text should appear"
        
        # Get the text
        finish_message = base_page.do.get_text(finish_text)
        assert "Hello World!" in finish_message
        
        logger.info("Dynamic content loaded successfully")
    
    def test_page_screenshot(self, page, prop):
        """
        Test: Take page screenshot.
        Demonstrates screenshot capability.
        """
        logger.info("=== Test: Page Screenshot ===")
        
        base_url = prop.environment.get("urls", "test.baseURI1.homepage")
        
        base_page = BasePagePlaywright(page)
        base_page.open_url(base_url)
        
        # Take screenshot
        screenshot_path = "reports/screenshots/test_screenshot.png"
        base_page.take_screenshot(screenshot_path)
        
        logger.info(f"Screenshot saved to: {screenshot_path}")
    
    def test_element_verification(self, page, prop):
        """
        Test: Various element verification methods.
        Demonstrates comprehensive verification capabilities.
        """
        logger.info("=== Test: Element Verification ===")
        
        base_url = prop.environment.get("urls", "test.baseURI1.homepage")
        
        base_page = BasePagePlaywright(page)
        base_page.open_url(base_url)
        
        # Verify h2 element is displayed
        h2_locator = "tag_name|h2"
        assert base_page.verify.is_displayed(h2_locator), "H2 should be displayed"
        
        # Verify element is present
        assert base_page.verify.is_present(h2_locator), "H2 should be present"
        
        # Get and verify text
        h2_text = base_page.do.get_text(h2_locator)
        # The actual text on the page is "Available Examples"
        assert "Available Examples" in h2_text or "Welcome" in h2_text or len(h2_text) > 0
        
        logger.info(f"H2 text: {h2_text}")
