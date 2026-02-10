"""
Converted from Java: com.anhtester.projects.crm.testcases.SignInTest
Source: AutomationFrameworkSelenium-main (Java/Selenium/TestNG)
Target: Python/Playwright/pytest using collab framework
"""
import pytest
from collab.core.utils.logger_factory import LoggerFactory
from projects.crm_selenium_converted.pageobjects.pw_pages.SignInPage import SignInPage
from projects.crm_selenium_converted.pageobjects.pw_pages.DashboardPage import DashboardPage

logger = LoggerFactory.get_logger("TEST")

BASE_URL = "https://crm.anhtester.com/admin/authentication"


class TestSignIn:
    """Converted from Java: SignInTest (CRM project)"""

    # Converted from: @Test(priority = 1, dataProvider = "getSignInDataHashTable")
    @pytest.mark.parametrize("email,password", [
        ("admin@example.com", "123456"),
        # TODO: Add more rows from the original Excel DataProvider
    ])
    def test_sign_in_with_data_provider(self, page, prop, email, password):
        """TC01_signInWithDataProvider"""
        sign_in = SignInPage(page)
        dashboard = DashboardPage(page)

        logger.info(f"Signing in with email: {email}")
        page.goto(BASE_URL)
        page.wait_for_load_state('domcontentloaded')

        assert "/signin" in page.url, "The url of sign in page not match."

        sign_in.clear_value_tb_tb_email()
        sign_in.clear_value_tb_tb_password()
        sign_in.input_text_tb_tb_email(email)
        sign_in.input_text_tb_tb_password(password)
        sign_in.click_btn_btn_sign_in()

        page.wait_for_load_state('domcontentloaded')
        assert "/dashboard" in page.url, "Sign in failed. Can not redirect to Dashboard page."
        logger.info("Sign in with data provider passed")

    # Converted from: @Test(priority = 2)
    def test_sign_in_with_admin_role(self, page, prop):
        """TC02_signInWithAdminRole"""
        sign_in = SignInPage(page)
        dashboard = DashboardPage(page)

        logger.info("Signing in with admin role")
        page.goto(BASE_URL)
        page.wait_for_load_state('domcontentloaded')

        assert "/signin" in page.url, "The url of sign in page not match."
        assert page.title() == "Sign in | RISE CRM | Anh Tester Demo", "The title of sign in page not match."

        sign_in.clear_value_tb_tb_email()
        sign_in.clear_value_tb_tb_password()
        sign_in.input_text_tb_tb_email("admin@example.com")
        sign_in.input_text_tb_tb_password("123456")
        sign_in.click_btn_btn_sign_in()

        page.wait_for_load_state('domcontentloaded')
        assert "/dashboard" in page.url, "Sign in failed. Can not redirect to Dashboard page."
        assert dashboard.is_present_mnu_mnu_dashboard(), "The menu Dashboard does not exist."
        logger.info("Sign in with admin role passed")

    # Converted from: @Test(priority = 3)
    def test_sign_in_with_client_role(self, page, prop):
        """TC03_signInWithClientRole"""
        sign_in = SignInPage(page)

        logger.info("Signing in with client role")
        page.goto(BASE_URL)
        page.wait_for_load_state('domcontentloaded')

        assert "/signin" in page.url, "The url of sign in page not match."
        assert page.title() == "Sign in | RISE CRM | Anh Tester Demo", "The title of sign in page not match."

        # TODO: Replace with actual client credentials from Excel DataProvider
        sign_in.clear_value_tb_tb_email()
        sign_in.clear_value_tb_tb_password()
        sign_in.input_text_tb_tb_email("client@example.com")
        sign_in.input_text_tb_tb_password("123456")
        sign_in.click_btn_btn_sign_in()

        page.wait_for_load_state('domcontentloaded')
        assert "Dashboard | RISE CRM" in page.title()
        logger.info("Sign in with client role passed")

    # Converted from: @Test(priority = 4)
    def test_login_perfex_crm(self, page, prop):
        """TC04_loginPerfexCRM"""
        sign_in = SignInPage(page)

        logger.info("Logging into Perfex CRM")
        page.goto("https://crm.anhtester.com/admin/authentication")
        page.wait_for_load_state('domcontentloaded')

        sign_in.clear_value_tb_tb_email()
        sign_in.input_text_tb_tb_email("admin@example.com")
        sign_in.clear_value_tb_tb_password()
        sign_in.input_text_tb_tb_password("123456")
        sign_in.click_btn_btn_sign_in()

        page.wait_for_load_state('domcontentloaded')
        assert page.title() == "Dashboard"
        logger.info("Login to Perfex CRM passed")
