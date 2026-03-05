import pytest
from collab.core.utils.logger_factory import LoggerFactory
from projects.saucedemo_76.pageobjects.pw_pages.LoginPage import LoginPage
from projects.saucedemo_76.pageobjects.pw_pages.ProductsPage import ProductsPage
from projects.saucedemo_76.pageobjects.pw_pages.CartPage import CartPage
from projects.saucedemo_76.pageobjects.pw_pages.CheckoutStepOnePage import CheckoutStepOnePage
from projects.saucedemo_76.pageobjects.pw_pages.CheckoutStepTwoPage import CheckoutStepTwoPage
from projects.saucedemo_76.pageobjects.pw_pages.CheckoutCompletePage import CheckoutCompletePage

logger = LoggerFactory.get_logger("TEST")


class TestCheckout:

    def test_complete_purchase_flow(self, page, prop):
        """
        Test complete checkout flow from login to order completion.
        Steps:
        1. Login with standard_user
        2. Add Sauce Labs Onesie to cart
        3. Navigate to cart and verify item
        4. Proceed to checkout and fill customer info
        5. Verify order summary and complete purchase
        6. Verify thank you message and return to products page
        """
        
        # Step 1: Navigate to login page and login
        logger.info("Step: Navigate to SauceDemo login page")
        base_url = prop.common.get("urls", "test.baseURI1.saucedemo.home")
        page.goto(base_url)
        page.wait_for_load_state('domcontentloaded')
        
        login = LoginPage(page)
        logger.info("Step: Enter credentials and login")
        login.input_text_tb_tb_username("standard_user")
        login.input_text_tb_tb_password("secret_sauce")
        login.click_btn_btn_login()
        page.wait_for_load_state('domcontentloaded')
        
        # Step 2: Add Sauce Labs Onesie to cart
        products = ProductsPage(page)
        logger.info("Step: Add Sauce Labs Onesie ($7.99) to cart")
        products.click_btn_btn_add_to_cart_onesie()
        
        # Step 3: Navigate to cart and verify item
        logger.info("Step: Navigate to cart")
        products.click_link_link_shopping_cart()
        page.wait_for_load_state('domcontentloaded')
        
        cart = CartPage(page)
        logger.info("Step: Verify cart contains Sauce Labs Onesie with correct price")
        item_name = cart.get_text_lb_lb_item_name()
        item_price = cart.get_text_lb_lb_item_price()
        assert item_name == "Sauce Labs Onesie", f"Expected 'Sauce Labs Onesie', got '{item_name}'"
        assert item_price == "$7.99", f"Expected '$7.99', got '{item_price}'"
        
        # Step 4: Click checkout and fill customer information
        logger.info("Step: Click Checkout button")
        cart.click_btn_btn_checkout()
        page.wait_for_load_state('domcontentloaded')
        
        checkout_step_one = CheckoutStepOnePage(page)
        logger.info("Step: Enter customer information (John Doe, 12345)")
        checkout_step_one.input_text_tb_tb_first_name("John")
        checkout_step_one.input_text_tb_tb_last_name("Doe")
        checkout_step_one.input_text_tb_tb_postal_code("12345")
        checkout_step_one.click_btn_btn_continue()
        page.wait_for_load_state('domcontentloaded')
        
        # Step 5: Verify checkout overview and complete purchase
        checkout_step_two = CheckoutStepTwoPage(page)
        logger.info("Step: Verify checkout overview shows correct item and price")
        overview_item_name = checkout_step_two.get_text_lb_lb_item_name()
        assert overview_item_name == "Sauce Labs Onesie", f"Expected 'Sauce Labs Onesie', got '{overview_item_name}'"
        
        logger.info("Step: Verify tax calculation (Item total + Tax = Total)")
        subtotal_text = checkout_step_two.get_text_lb_lb_subtotal()
        tax_text = checkout_step_two.get_text_lb_lb_tax()
        total_text = checkout_step_two.get_text_lb_lb_total()
        
        # Extract numeric values
        subtotal = float(subtotal_text.replace("Item total: $", ""))
        tax = float(tax_text.replace("Tax: $", ""))
        total = float(total_text.replace("Total: $", ""))
        
        assert abs((subtotal + tax) - total) < 0.01, f"Tax calculation mismatch: {subtotal} + {tax} != {total}"
        logger.info(f"Tax calculation verified: ${subtotal} + ${tax} = ${total}")
        
        logger.info("Step: Click Finish to complete order")
        checkout_step_two.click_btn_btn_finish()
        page.wait_for_load_state('domcontentloaded')
        
        # Step 6: Verify order completion and return to products page
        checkout_complete = CheckoutCompletePage(page)
        logger.info("Step: Verify 'Thank you for your order!' message")
        thank_you_message = checkout_complete.get_text_lb_lb_thank_you_message()
        assert thank_you_message == "Thank you for your order!", f"Expected 'Thank you for your order!', got '{thank_you_message}'"
        
        logger.info("Step: Click Back Home button")
        checkout_complete.click_btn_btn_back_home()
        page.wait_for_load_state('domcontentloaded')
        
        logger.info("Step: Verify returned to Products page")
        assert "inventory.html" in page.url, f"Expected to return to inventory.html, but got {page.url}"
        assert products.is_present_link_link_shopping_cart(), "Shopping cart link not present on Products page"
        
        logger.info("✅ Test completed successfully!")
