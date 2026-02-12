import pytest
from collab.core.utils.logger_factory import LoggerFactory
from projects.saucedemo_22.pageobjects.pw_pages.LoginPage import LoginPage
from projects.saucedemo_22.pageobjects.pw_pages.ProductsPage import ProductsPage
from projects.saucedemo_22.pageobjects.pw_pages.ProductDetailPage import ProductDetailPage

logger = LoggerFactory.get_logger("TEST")


class TestProduct:

    def test_view_product_details(self, page, prop):
        logger.info("Step: Navigate to SauceDemo login page")
        base_url = prop.common.get("urls", "test.baseURI")
        page.goto(base_url)
        page.wait_for_load_state('domcontentloaded')

        login = LoginPage(page)
        logger.info("Step: Login with valid credentials")
        login.input_text_tb_tb_username("standard_user")
        login.input_text_tb_tb_password("secret_sauce")
        login.click_btn_btn_login()
        page.wait_for_load_state('domcontentloaded')

        products = ProductsPage(page)
        logger.info("Step: Click on Sauce Labs Backpack product name to open detail page")
        products.click_link_link_product_name_dynamic("4")
        page.wait_for_load_state('domcontentloaded')

        detail = ProductDetailPage(page)
        logger.info("Step: Verify product name is 'Sauce Labs Backpack'")
        product_name = detail.get_text_lb_lb_product_name()
        assert product_name == "Sauce Labs Backpack", (
            f"Expected product name 'Sauce Labs Backpack', but got ''{product_name}''"
        )

        logger.info("Step: Verify product description contains expected text")
        product_desc = detail.get_text_lb_lb_product_desc()
        assert "carry.allTheThings()" in product_desc, (
            f"Expected description to contain 'carry.allTheThings()', but got: {product_desc}"
        )

        logger.info("Step: Verify product price is $29.99")
        product_price = detail.get_text_lb_lb_product_price()
        assert product_price == "$29.99", (
            f"Expected price '$29.99', but got ''{product_price}''"
        )

        logger.info("Step: Add to cart from detail page")
        detail.click_btn_btn_add_to_cart()
        page.wait_for_load_state('domcontentloaded')

        logger.info("Step: Verify cart badge shows 1")
        cart_badge_text = detail.get_text_lb_lb_cart_badge()
        assert cart_badge_text == "1", (
            f"Expected cart badge to show '1', but got ''{cart_badge_text}''"
        )

        logger.info("Step: Click Back to products")
        detail.click_btn_btn_back_to_products()
        page.wait_for_load_state('domcontentloaded')

        products = ProductsPage(page)
        logger.info("Step: Verify return to inventory page (Products heading visible)")
        assert products.is_present_lb_lb_product_name(), "Failed to return to products page"

        logger.info("Test completed successfully!")


