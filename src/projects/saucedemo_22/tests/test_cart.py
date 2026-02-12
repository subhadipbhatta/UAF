import pytest
from collab.core.utils.logger_factory import LoggerFactory
from projects.saucedemo_22.pageobjects.pw_pages.LoginPage import LoginPage
from projects.saucedemo_22.pageobjects.pw_pages.ProductsPage import ProductsPage
from projects.saucedemo_22.pageobjects.pw_pages.CartPage import CartPage

logger = LoggerFactory.get_logger("TEST")


class TestCart:

    def test_cart_remove_and_continue_shopping(self, page, prop):
        logger.info("Step: Navigate to SauceDemo login page")
        base_url = prop.common.get("urls", "test.baseURI")
        page.goto(base_url)
        page.wait_for_load_state('domcontentloaded')

        login = LoginPage(page)
        logger.info("Step: Enter credentials and login")
        login.input_text_tb_tb_username("standard_user")
        login.input_text_tb_tb_password("secret_sauce")
        login.click_btn_btn_login()
        page.wait_for_load_state('domcontentloaded')

        products = ProductsPage(page)
        logger.info("Step: Add Sauce Labs Backpack to cart")
        products.click_btn_btn_add_backpack()

        logger.info("Step: Add Sauce Labs Bike Light to cart")
        products.click_btn_btn_add_bike_light()

        logger.info("Step: Add Sauce Labs Bolt T-Shirt to cart")
        products.click_btn_btn_add_tshirt()

        logger.info("Step: Navigate to cart")
        products.click_link_link_cart()
        page.wait_for_load_state('domcontentloaded')

        cart = CartPage(page)
        logger.info("Step: Verify 3 items are present in cart")
        cart_items = cart.get_text_div_div_cart_items()
        assert len(cart_items) == 3, f"Expected 3 items in cart, but found {len(cart_items)}"

        logger.info("Step: Remove Sauce Labs Bike Light from cart")
        cart.click_btn_btn_remove_item_dynamic("sauce-labs-bike-light")
        page.wait_for_load_state('domcontentloaded')

        logger.info("Step: Verify 2 items remain in cart after removal")
        cart_items = cart.get_text_div_div_cart_items()
        assert len(cart_items) == 2, f"Expected 2 items in cart after removal, but found {len(cart_items)}"

        logger.info("Step: Verify item prices show Backpack and T-Shirt only")
        prices = cart.get_text_lb_lb_item_price()
        price_values = [p.replace("$", "") for p in prices]
        assert "29.99" in price_values, "Backpack price $29.99 not found in cart"
        assert "15.99" in price_values, "T-Shirt price $15.99 not found in cart"
        assert len(price_values) == 2, f"Expected 2 prices, but found {len(price_values)}"

        logger.info("Step: Click Continue Shopping to go back to products")
        cart.click_btn_btn_continue_shopping()
        page.wait_for_load_state('domcontentloaded')

        products = ProductsPage(page)
        logger.info("Step: Add Sauce Labs Fleece Jacket to cart")
        products.click_btn_btn_add_fleece_jacket()

        logger.info("Step: Navigate to cart again")
        products.click_link_link_cart()
        page.wait_for_load_state('domcontentloaded')

        cart = CartPage(page)
        logger.info("Step: Verify 3 items are now in cart")
        cart_items = cart.get_text_div_div_cart_items()
        assert len(cart_items) == 3, f"Expected 3 items in cart, but found {len(cart_items)}"

        logger.info("Step: Verify total price is correct")
        prices = cart.get_text_lb_lb_item_price()
        price_values = [float(p.replace("$", "")) for p in prices]
        total = sum(price_values)
        expected_total = 29.99 + 15.99 + 49.99  # Backpack + T-Shirt + Fleece Jacket = 95.97
        assert abs(total - expected_total) < 0.01, f"Expected total ~${expected_total}, but got ${total}"

        logger.info("Test completed successfully!")
    def test_sort_and_verify_cart_prices(self, page, prop):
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
        logger.info("Step: Sort products by Price (low to high)")
        products.drop_down_select_item_by_value_ddn_dd_sort("lohi")
        page.wait_for_load_state('domcontentloaded')

        logger.info("Step: Verify the first product is the cheapest (Sauce Labs Onesie - $7.99)")
        product_names = products.get_text_lb_lb_product_name()
        product_prices = products.get_text_lb_lb_product_price()
        assert product_names[0] == "Sauce Labs Onesie", (
            f"Expected first product to be 'Sauce Labs Onesie', but got '{product_names[0]}'"
        )
        assert product_prices[0] == "$7.99", (
            f"Expected first product price to be '$7.99', but got '{product_prices[0]}'"
        )

        logger.info("Step: Add the first 3 products to cart")
        # After sorting by price low-to-high: Onesie ($7.99), Bike Light ($9.99), Bolt T-Shirt ($15.99)
        products.click_btn_btn_add_onesie()
        products.click_btn_btn_add_bike_light()
        products.click_btn_btn_add_tshirt()

        logger.info("Step: Verify cart badge shows 3 items")
        cart_badge_text = products.get_text_lb_lb_cart_badge()
        assert cart_badge_text == "3", (
            f"Expected cart badge to show '3', but got '{cart_badge_text}'"
        )

        logger.info("Step: Open cart")
        products.click_link_link_cart()
        page.wait_for_load_state('domcontentloaded')

        cart = CartPage(page)
        logger.info("Step: Verify cart contains 3 items")
        cart_items = cart.get_text_div_div_cart_items()
        assert len(cart_items) == 3, (
            f"Expected 3 items in cart, but found {len(cart_items)}"
        )

        logger.info("Step: Verify total price is correct ($7.99 + $9.99 + $15.99 = $33.97)")
        prices = cart.get_text_lb_lb_item_price()
        price_values = [float(p.replace("$", "")) for p in prices]
        total = sum(price_values)
        expected_total = 7.99 + 9.99 + 15.99  # = 33.97
        assert abs(total - expected_total) < 0.01, (
            f"Expected total ~${expected_total}, but got ${total}"
        )

        logger.info("Step: Verify each item quantity is 1")
        quantities = cart.get_text_lb_lb_item_quantity()
        assert len(quantities) == 3, (
            f"Expected 3 quantity entries, but found {len(quantities)}"
        )
        for i, qty in enumerate(quantities):
            assert qty == "1", (
                f"Expected quantity '1' for item {i+1}, but got '{qty}'"
            )

        logger.info("Test completed successfully!")