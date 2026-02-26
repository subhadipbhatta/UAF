import pytest
from collab.core.utils.logger_factory import LoggerFactory
from projects.saucedemo_05.pageobjects.pw_pages.LoginPage import LoginPage
from projects.saucedemo_05.pageobjects.pw_pages.ProductsPage import ProductsPage
from projects.saucedemo_05.pageobjects.pw_pages.CartPage import CartPage

logger = LoggerFactory.get_logger("TEST")


class TestCart:

    def test_add_remove_items_and_verify_cart(self, page, prop):
        logger.info("Step: Navigate to Saucedemo login page")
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
        logger.info("Step: Verify Products page loaded")
        assert products.is_present_lb_lb_title(), "Products page did not load"

        logger.info("Step: Add Backpack ($29.99) to cart")
        products.click_btn_btn_add_to_cart_dynamic("sauce-labs-backpack")

        logger.info("Step: Add Bike Light ($9.99) to cart")
        products.click_btn_btn_add_to_cart_dynamic("sauce-labs-bike-light")

        logger.info("Step: Add T-Shirt ($15.99) to cart")
        products.click_btn_btn_add_to_cart_dynamic("sauce-labs-bolt-t-shirt")

        logger.info("Step: Verify cart badge shows 3 items")
        assert products.get_text_lb_lb_cart_badge() == "3", "Cart badge should show 3"

        logger.info("Step: Go to cart")
        products.click_link_link_cart()
        page.wait_for_load_state('domcontentloaded')

        cart = CartPage(page)
        logger.info("Step: Verify cart page loaded")
        assert cart.is_present_lb_lb_title(), "Cart page did not load"

        logger.info("Step: Remove Bike Light from cart")
        cart.click_btn_btn_remove_dynamic("sauce-labs-bike-light")

        logger.info("Step: Verify cart now shows 2 items")
        assert cart.get_text_lb_lb_cart_badge() == "2", "Cart badge should show 2 after removal"

        logger.info("Step: Verify remaining items are Backpack and T-Shirt")
        item_names = cart.get_text_div_div_cart_item_names()
        assert len(item_names) == 2, f"Expected 2 items in cart, got {len(item_names)}"
        assert "Sauce Labs Backpack" in item_names, "Backpack should be in cart"
        assert "Sauce Labs Bolt T-Shirt" in item_names, "T-Shirt should be in cart"

        logger.info("Step: Verify total is recalculated ($29.99 + $15.99)")
        prices = cart.get_text_div_div_cart_item_prices()
        price_values = [float(p.replace("$", "")) for p in prices]
        total = sum(price_values)
        assert total == pytest.approx(45.98), f"Expected total $45.98, got ${total}"

        logger.info("Step: Continue shopping")
        cart.click_btn_btn_continue_shopping()
        page.wait_for_load_state('domcontentloaded')

        logger.info("Step: Verify back on Products page")
        assert products.is_present_lb_lb_title(), "Products page did not load after continue shopping"

        logger.info("Step: Add Fleece Jacket ($49.99) to cart")
        products.click_btn_btn_add_to_cart_dynamic("sauce-labs-fleece-jacket")

        logger.info("Step: Verify cart badge shows 3 items")
        assert products.get_text_lb_lb_cart_badge() == "3", "Cart badge should show 3 after adding jacket"

        logger.info("Step: Go to cart")
        products.click_link_link_cart()
        page.wait_for_load_state('domcontentloaded')

        logger.info("Step: Verify final cart has 3 items")
        cart = CartPage(page)
        final_names = cart.get_text_div_div_cart_item_names()
        assert len(final_names) == 3, f"Expected 3 items in final cart, got {len(final_names)}"
        assert "Sauce Labs Backpack" in final_names, "Backpack should be in final cart"
        assert "Sauce Labs Bolt T-Shirt" in final_names, "T-Shirt should be in final cart"
        assert "Sauce Labs Fleece Jacket" in final_names, "Fleece Jacket should be in final cart"

        logger.info("Step: Verify final cart total ($29.99 + $15.99 + $49.99 = $95.97)")
        final_prices = cart.get_text_div_div_cart_item_prices()
        final_price_values = [float(p.replace("$", "")) for p in final_prices]
        final_total = sum(final_price_values)
        assert final_total == pytest.approx(95.97), f"Expected final total $95.97, got ${final_total}"

        logger.info("Step: Cart verification complete - all assertions passed")
