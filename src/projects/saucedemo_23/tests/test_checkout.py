import pytest
from collab.core.utils.logger_factory import LoggerFactory
from projects.saucedemo_23.pageobjects.pw_pages.LoginPage import LoginPage
from projects.saucedemo_23.pageobjects.pw_pages.ProductsPage import ProductsPage
from projects.saucedemo_23.pageobjects.pw_pages.CartPage import CartPage
from projects.saucedemo_23.pageobjects.pw_pages.CheckoutStep1Page import CheckoutStep1Page
from projects.saucedemo_23.pageobjects.pw_pages.CheckoutStep2Page import CheckoutStep2Page
from projects.saucedemo_23.pageobjects.pw_pages.CheckoutCompletePage import CheckoutCompletePage

logger = LoggerFactory.get_logger("TEST")


class TestCheckout:

    def test_complete_purchase_flow(self, page, prop):
        logger.info("Step: Navigate to https://www.saucedemo.com")
        base_url = prop.common.get("urls", "test.baseURI")
        page.goto(base_url)
        page.wait_for_load_state('domcontentloaded')

        login = LoginPage(page)
        logger.info("Step: Login with standard_user / secret_sauce")
        login.input_text_tb_tb_username("standard_user")
        login.input_text_tb_tb_password("secret_sauce")
        login.click_btn_btn_login()
        page.wait_for_load_state('domcontentloaded')

        products = ProductsPage(page)
        logger.info("Step: Add Sauce Labs Onesie ($7.99) to cart")
        products.click_btn_btn_add_onesie()
        page.wait_for_load_state('domcontentloaded')

        logger.info("Step: Navigate to cart, click Checkout")
        products.click_link_link_cart()
        page.wait_for_load_state('domcontentloaded')

        cart = CartPage(page)
        logger.info("Step: Verify cart contains correct item and price")
        cart_item_names = cart.get_text_lb_lb_item_name()
        cart_item_prices = cart.get_text_lb_lb_item_price()
        
        if isinstance(cart_item_names, list):
            assert "Sauce Labs Onesie" in cart_item_names, (
                f"'Sauce Labs Onesie' not found in cart items: {cart_item_names}"
            )
        else:
            assert cart_item_names == "Sauce Labs Onesie", (
                f"Expected 'Sauce Labs Onesie', but got '{cart_item_names}'"
            )
        
        if isinstance(cart_item_prices, list):
            assert "$7.99" in cart_item_prices, (
                f"'$7.99' not found in cart prices: {cart_item_prices}"
            )
        else:
            assert cart_item_prices == "$7.99", (
                f"Expected '$7.99', but got '{cart_item_prices}'"
            )

        logger.info("Step: Click Checkout button")
        cart.click_btn_btn_checkout()
        page.wait_for_load_state('domcontentloaded')

        checkout_step1 = CheckoutStep1Page(page)
        logger.info("Step: Enter First Name: John")
        checkout_step1.input_text_tb_tb_first_name("John")
        logger.info("Step: Enter Last Name: Doe")
        checkout_step1.input_text_tb_tb_last_name("Doe")
        logger.info("Step: Enter Zip Code: 12345")
        checkout_step1.input_text_tb_tb_postal_code("12345")
        logger.info("Step: Click Continue")
        checkout_step1.click_btn_btn_continue()
        page.wait_for_load_state('domcontentloaded')

        checkout_step2 = CheckoutStep2Page(page)
        logger.info("Step: Verify Checkout Overview shows correct item and price")
        overview_item_names = checkout_step2.get_text_lb_lb_item_name()
        overview_item_prices = checkout_step2.get_text_lb_lb_item_price()
        
        if isinstance(overview_item_names, list):
            assert "Sauce Labs Onesie" in overview_item_names, (
                f"'Sauce Labs Onesie' not found in checkout overview: {overview_item_names}"
            )
        else:
            assert overview_item_names == "Sauce Labs Onesie", (
                f"Expected 'Sauce Labs Onesie', but got '{overview_item_names}'"
            )
        
        if isinstance(overview_item_prices, list):
            assert "$7.99" in overview_item_prices, (
                f"'$7.99' not found in checkout prices: {overview_item_prices}"
            )
        else:
            assert overview_item_prices == "$7.99", (
                f"Expected '$7.99', but got '{overview_item_prices}'"
            )

        logger.info("Step: Verify Tax is calculated (Item total + Tax = Total)")
        subtotal_text = checkout_step2.get_text_lb_lb_subtotal()
        tax_text = checkout_step2.get_text_lb_lb_tax()
        total_text = checkout_step2.get_text_lb_lb_total()
        
        # Extract numeric values
        item_total = float(subtotal_text.replace("Item total: $", ""))
        tax = float(tax_text.replace("Tax: $", ""))
        total = float(total_text.replace("Total: $", ""))
        
        calculated_total = item_total + tax
        assert abs(calculated_total - total) < 0.01, (
            f"Tax calculation mismatch: {item_total} + {tax} = {calculated_total}, but total shows {total}"
        )
        logger.info(f"Tax calculation verified: ${item_total} + ${tax} = ${total}")

        logger.info("Step: Click Finish")
        checkout_step2.click_btn_btn_finish()
        page.wait_for_load_state('domcontentloaded')

        checkout_complete = CheckoutCompletePage(page)
        logger.info("Step: Verify 'Thank you for your order!' message")
        thank_you_message = checkout_complete.get_text_lb_lb_thank_you_message()
        assert thank_you_message == "Thank you for your order!", (
            f"Expected 'Thank you for your order!', but got '{thank_you_message}'"
        )

        logger.info("Step: Click 'Back Home' button")
        checkout_complete.click_btn_btn_back_home()
        page.wait_for_load_state('domcontentloaded')

        logger.info("Step: Verify returned to Products page")
        assert "inventory.html" in page.url, (
            f"Expected to return to inventory page, but URL is '{page.url}'"
        )
        
        logger.info("Test completed successfully!")
