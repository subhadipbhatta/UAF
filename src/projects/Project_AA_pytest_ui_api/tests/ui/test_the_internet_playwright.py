"""
Playwright Test Examples for The Internet Application
This file demonstrates Playwright automation using the generated Page Object Model.

NOTE: Before running these tests:
1. Generate Playwright POMs by running:
   python auto_pom_generator_playwright.py write
   (from the pagejsons_playwright directory)
2. Ensure Playwright is installed:
   pip install playwright
   playwright install
"""
import time
import pytest

from collab.core.utils.logger_factory import LoggerFactory

logger = LoggerFactory.get_logger("TEST")


class PageObjectsPlaywright:
    """
    Page Objects container for Playwright tests.
    
    Note: Uncomment imports after generating POMs using auto_pom_generator_playwright.py
    """

    def __init__(self, page, prop):
        self.page = page
        self.prop = prop
        
        # Uncomment these imports after generating POMs
        # from projects.Project_AA_pytest_ui_api.pageobjects.pw_actions.HomePage import HomePage
        # from projects.Project_AA_pytest_ui_api.pageobjects.pw_verifications.HomePageVerification import HomePageVerification
        
        # self.home = HomePage(page)
        # self.home_verify = HomePageVerification(page)
        
        self.base_url = prop.environment.get("urls", "test.baseURI3.theinternet.home")
        self.path_url_dynamic_loading = prop.environment.get("urls", "test.baseURI4.theinternet.dynamicloading")


class TestTheInternetPlaywright:
    """
    Playwright test suite for The Internet application.
    These tests demonstrate side-by-side comparison with Selenium tests.
    """

    @pytest.mark.skip(reason="Enable after generating POMs with auto_pom_generator_playwright.py")
    def test_dynamic_loading_playwright(self, page, prop):
        """
        Test dynamic loading functionality using Playwright.
        
        This test verifies:
        1. Initial state of elements
        2. Element visibility changes during loading
        3. Final state after content loads
        """
        page_obj = PageObjectsPlaywright(page, prop)
        page_obj.home.open_url(page_obj.path_url_dynamic_loading)
        logger.info(" --- Playwright: first phase --- ")

        # Verify initial state
        assert page_obj.home_verify.is_present_btn_start_loading() is True
        assert page_obj.home_verify.is_present_div_loading() is False
        assert page_obj.home_verify.is_present_lb_hello_world() is False

        logger.info(" --- Playwright: second phase --- ")
        page_obj.home.click_btn_start_loading()

        # Verify loading state
        assert page_obj.home.verify.is_displayed(page_obj.home.btn_start_loading) == False
        assert page_obj.home.verify.is_displayed(page_obj.home.div_loading) == True
        assert page_obj.home.verify.is_displayed(page_obj.home.lb_hello_world) == False

        time.sleep(4)
        logger.info(" --- Playwright: third phase --- ")

        # Verify final state
        assert page_obj.home.verify.is_displayed(page_obj.home.lb_hello_world) == True
        assert page_obj.home.get_text_lb_hello_world() == "Hello World!"

    @pytest.mark.skip(reason="Enable after generating POMs with auto_pom_generator_playwright.py")
    def test_form_input_playwright(self, page, prop):
        """
        Test form input functionality using Playwright.
        
        This test demonstrates:
        1. Text input
        2. Value retrieval
        3. Element interaction
        """
        page_obj = PageObjectsPlaywright(page, prop)
        page_obj.home.open_url(page_obj.base_url)
        
        logger.info("Testing form input with Playwright")
        
        # Input text into username field
        page_obj.home.setText_tb_form_username("testuser")
        
        # Verify the value was set
        username_value = page_obj.home.getValue_tb_form_username()
        assert username_value == "testuser"
        
        # Clear the field
        page_obj.home.clearText_tb_form_username()
        
        # Verify field is empty
        username_value = page_obj.home.getValue_tb_form_username()
        assert username_value == ""
        
        logger.info("Form input test completed successfully")

    @pytest.mark.skip(reason="Enable after generating POMs with auto_pom_generator_playwright.py")
    def test_checkbox_interaction_playwright(self, page, prop):
        """
        Test checkbox interaction using Playwright.
        
        This test demonstrates:
        1. Checking checkboxes
        2. Unchecking checkboxes
        3. Verifying checkbox state
        """
        page_obj = PageObjectsPlaywright(page, prop)
        page_obj.home.open_url(page_obj.base_url + "/checkboxes")
        
        logger.info("Testing checkbox interaction with Playwright")
        
        # Check first checkbox
        page_obj.home.check_chk_checkbox_1()
        assert page_obj.home.isChecked_chk_checkbox_1() is True
        
        # Uncheck first checkbox
        page_obj.home.unCheck_chk_checkbox_1()
        assert page_obj.home.isChecked_chk_checkbox_1() is False
        
        logger.info("Checkbox interaction test completed successfully")

    @pytest.mark.skip(reason="Enable after generating POMs with auto_pom_generator_playwright.py")
    def test_dropdown_selection_playwright(self, page, prop):
        """
        Test dropdown selection using Playwright.
        
        This test demonstrates:
        1. Selecting dropdown options by index
        2. Selecting by value
        3. Selecting by text
        4. Verifying selected values
        """
        page_obj = PageObjectsPlaywright(page, prop)
        page_obj.home.open_url(page_obj.base_url + "/dropdown")
        
        logger.info("Testing dropdown selection with Playwright")
        
        # Select by index
        page_obj.home.selectByIndex_ddn_dropdown_1(2)
        selected_value = page_obj.home.getSelectedValue_ddn_dropdown_1()
        assert selected_value == "1"
        
        # Select by value
        page_obj.home.selectByValue_ddn_dropdown_1("2")
        selected_value = page_obj.home.getSelectedValue_ddn_dropdown_1()
        assert selected_value == "2"
        
        logger.info("Dropdown selection test completed successfully")

    def test_basic_playwright_functionality(self, page, prop):
        """
        Basic Playwright test that doesn't require generated POMs.
        This test demonstrates basic Playwright functionality.
        """
        logger.info("Running basic Playwright test")
        
        base_url = prop.environment.get("urls", "test.baseURI3.theinternet.home")
        
        # Navigate to page
        page.goto(base_url)
        
        # Verify page title
        title = page.title()
        logger.info(f"Page title: {title}")
        assert "The Internet" in title
        
        # Find and verify h2 element
        h2_element = page.locator("h2")
        assert h2_element.is_visible()
        
        h2_text = h2_element.inner_text()
        logger.info(f"H2 text: {h2_text}")
        assert "Available Examples" in h2_text or "Welcome" in h2_text
        
        logger.info("Basic Playwright test completed successfully")


# Instructions for running Playwright tests:
# 
# 1. Generate Playwright POMs:
#    cd src/projects/Project_AA_pytest_ui_api
#    python ../../collab/ui/utils/pom_generator/auto_pom_generator_playwright.py write
#
# 2. Run Playwright tests:
#    pytest tests/ui/test_the_internet_playwright.py -v
#
# 3. Run specific test:
#    pytest tests/ui/test_the_internet_playwright.py::TestTheInternetPlaywright::test_basic_playwright_functionality -v
#
# 4. Run with conftest_playwright.py:
#    pytest tests/ui/test_the_internet_playwright.py --conftest tests/ui/conftest_playwright.py -v
