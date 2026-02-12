import pytest
from collab.core.utils.logger_factory import LoggerFactory
from projects.saucedemo_22.pageobjects.pw_pages.LoginPage import LoginPage
from projects.saucedemo_22.pageobjects.pw_pages.ProductsPage import ProductsPage

logger = LoggerFactory.get_logger("TEST")


class TestLogin:

    def test_locked_out_user_validation(self, page, prop):
        logger.info("Step: Navigate to saucedemo login page")
        base_url = prop.environment.get("urls", "test.baseURI1.saucedemo.home")
        page.goto(base_url)
        page.wait_for_load_state('domcontentloaded')

        login = LoginPage(page)
        
        logger.info("Step: Attempt login with locked_out_user")
        login.input_text_tb_username("locked_out_user")
        login.input_text_tb_password("secret_sauce")
        login.click_btn_login()
        page.wait_for_load_state('domcontentloaded')

        logger.info("Step: Verify error message for locked out user")
        error_text = login.get_text_lb_error_message()
        assert "Sorry, this user has been locked out" in error_text, f"Expected locked out error but got: {error_text}"

        logger.info("Step: Clear fields and login with standard_user")
        login.clear_value_tb_username()
        login.clear_value_tb_password()
        login.input_text_tb_username("standard_user")
        login.input_text_tb_password("secret_sauce")
        login.click_btn_login()
        page.wait_for_load_state('domcontentloaded')

        logger.info("Step: Verify Products page loaded successfully")
        products = ProductsPage(page)
        assert products.is_present_lb_page_title(), "Products page did not load"
        assert "Products" in page.url or "inventory" in page.url, f"Not on products page: {page.url}"
