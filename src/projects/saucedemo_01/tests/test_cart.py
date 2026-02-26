import pytest
from collab.core.utils.logger_factory import LoggerFactory
from projects.saucedemo_01.pageobjects.pw_pages.LoginPage import LoginPage
from projects.saucedemo_01.pageobjects.pw_pages.ProductsPage import ProductsPage
from projects.saucedemo_01.pageobjects.pw_pages.CartPage import CartPage

logger = LoggerFactory.get_logger("TEST")


class TestCart:

    def test_cart_add_remove_and_verify_totals(self, page, prop):
        logger.info("Step: Navigate to SauceDemo login page")
        base_url = prop.common.get("urls", "test.baseURI1.saucedemo.home")
        page.goto(base_url)
        page.wait_for_load_state('domcontentloaded')

        login = LoginPage(page)
        logger.info("Step: Enter credentials and login")
        username = prop.common.get("credentials", "username")
        password = prop.common.get("credentials", "password")
        login.input_text_tb_tb_username(username)
        login.input_text_tb_tb_password(password)
        login.click_btn_btn_login()
        page.wait_for_load_state('domcontentloaded')

        products = ProductsPage(page)
        logger.info("Step: Verify Products page loaded")
        assert products.is_present_lb_lb_title(), "Products page did not load"

        logger.info("Step: Add Sauce Labs Backpack ($29.99) to cart")
        products.click_btn_btn_add_to_cart_backpack()

        logger.info("Step: Add Sauce Labs Bike Light ($9.99) to cart")
        products.click_btn_btn_add_to_cart_bike_light()

        logger.info("Step: Add Sauce Labs Bolt T-Shirt ($15.99) to cart")
        products.click_btn_btn_add_to_cart_bolt_tshirt()

        logger.info("Step: Verify cart badge shows 3 items")
        badge_text = products.get_text_lb_lb_cart_badge()
        assert badge_text == "3", f"Expected cart badge '3', got '{badge_text}'"

        logger.info("Step: Navigate to cart")
        products.click_link_link_cart()
        page.wait_for_load_state('domcontentloaded')

        cart = CartPage(page)
        logger.info("Step: Verify 3 items are present in cart")
        item_count = page.locator("xpath=//*[@data-test='inventory-item']").count()
        assert item_count == 3, f"Expected 3 items in cart, but found {item_count}"

        logger.info("Step: Remove Sauce Labs Bike Light from cart")
        cart.click_btn_btn_remove_bike_light()

        logger.info("Step: Verify cart now shows only 2 items")
        item_count = page.locator("xpath=//*[@data-test='inventory-item']").count()
        assert item_count == 2, f"Expected 2 items in cart after removal, but found {item_count}"

        logger.info("Step: Verify total is recalculated ($29.99 + $15.99 = $45.98)")
        prices = page.locator("xpath=//*[@data-test='inventory-item-price']").all_inner_texts()
        price_values = [float(p.replace("$", "")) for p in prices]
        total = sum(price_values)
        expected_total = 29.99 + 15.99
        assert abs(total - expected_total) < 0.01, (
            f"Expected total ${expected_total:.2f}, got ${total:.2f}"
        )

        logger.info("Step: Click Continue Shopping to go back to products")
        cart.click_btn_btn_continue_shopping()
        page.wait_for_load_state('domcontentloaded')

        products = ProductsPage(page)
        logger.info("Step: Add Sauce Labs Fleece Jacket ($49.99) to cart")
        products.click_btn_btn_add_to_cart_fleece_jacket()

        logger.info("Step: Navigate to cart again")
        products.click_link_link_cart()
        page.wait_for_load_state('domcontentloaded')

        cart = CartPage(page)
        logger.info("Step: Verify final cart has 3 items")
        item_count = page.locator("xpath=//*[@data-test='inventory-item']").count()
        assert item_count == 3, f"Expected 3 items in cart, but found {item_count}"

        logger.info("Step: Verify final total is correct ($29.99 + $15.99 + $49.99 = $95.97)")
        prices = page.locator("xpath=//*[@data-test='inventory-item-price']").all_inner_texts()
        price_values = [float(p.replace("$", "")) for p in prices]
        total = sum(price_values)
        expected_total = 29.99 + 15.99 + 49.99
        assert abs(total - expected_total) < 0.01, (
            f"Expected final total ${expected_total:.2f}, got ${total:.2f}"
        )
        logger.info("Step: Cart verification complete - 3 items totaling $95.97")
