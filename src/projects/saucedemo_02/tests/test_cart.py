import pytest
from collab.core.utils.logger_factory import LoggerFactory
from projects.saucedemo_02.pageobjects.pw_pages.LoginPage import LoginPage
from projects.saucedemo_02.pageobjects.pw_pages.ProductsPage import ProductsPage
from projects.saucedemo_02.pageobjects.pw_pages.CartPage import CartPage

logger = LoggerFactory.get_logger("TEST")


class TestCart:

    def test_cart_remove_and_continue_shopping(self, page, prop):
        logger.info("Step: Navigate to SauceDemo login page")
        base_url = prop.common.get("urls", "test.baseURI1.saucedemo.home")
        page.goto(base_url)
        page.wait_for_load_state('domcontentloaded')

        login = LoginPage(page)
        logger.info("Step: Enter credentials and login")
        login.input_text_tb_tb_username(prop.common.get("credentials", "username"))
        login.input_text_tb_tb_password(prop.common.get("credentials", "password"))
        login.click_btn_btn_login()
        page.wait_for_load_state('domcontentloaded')

        products = ProductsPage(page)
        logger.info("Step: Add Sauce Labs Backpack ($29.99) to cart")
        products.click_btn_btn_add_backpack()

        logger.info("Step: Add Sauce Labs Bike Light ($9.99) to cart")
        products.click_btn_btn_add_bike_light()

        logger.info("Step: Add Sauce Labs Bolt T-Shirt ($15.99) to cart")
        products.click_btn_btn_add_tshirt()

        logger.info("Step: Navigate to cart")
        products.click_link_link_cart()
        page.wait_for_load_state('domcontentloaded')

        cart = CartPage(page)
        logger.info("Step: Remove Sauce Labs Bike Light from cart")
        cart.click_btn_btn_remove_item_dynamic("sauce-labs-bike-light")
        page.wait_for_load_state('domcontentloaded')

        logger.info("Step: Verify cart now shows only 2 items")
        cart_items = cart.get_text_div_div_cart_items()
        assert len(cart_items) == 2, f"Expected 2 items in cart, but found {len(cart_items)}"

        logger.info("Step: Verify total is recalculated ($29.99 + $15.99)")
        prices = cart.get_text_lb_lb_item_price()
        price_values = [float(p.replace("$", "")) for p in prices]
        total = sum(price_values)
        expected_total = 29.99 + 15.99  # Backpack + T-Shirt = 45.98
        assert abs(total - expected_total) < 0.01, f"Expected total ~${expected_total}, but got ${total}"

        logger.info("Step: Click Continue Shopping to go back to products")
        cart.click_btn_btn_continue_shopping()
        page.wait_for_load_state('domcontentloaded')

        products = ProductsPage(page)
        logger.info("Step: Add Sauce Labs Fleece Jacket ($49.99) to cart")
        products.click_btn_btn_add_fleece_jacket()

        logger.info("Step: Navigate to cart again")
        products.click_link_link_cart()
        page.wait_for_load_state('domcontentloaded')

        cart = CartPage(page)
        logger.info("Step: Verify final cart has 3 items")
        cart_items = cart.get_text_div_div_cart_items()
        assert len(cart_items) == 3, f"Expected 3 items in cart, but found {len(cart_items)}"

        logger.info("Step: Verify final cart total is correct ($29.99 + $15.99 + $49.99 = $95.97)")
        prices = cart.get_text_lb_lb_item_price()
        price_values = [float(p.replace("$", "")) for p in prices]
        total = sum(price_values)
        expected_total = 29.99 + 15.99 + 49.99  # Backpack + T-Shirt + Fleece Jacket = 95.97
        assert abs(total - expected_total) < 0.01, f"Expected total ~${expected_total}, but got ${total}"

        logger.info("Test completed successfully!")
