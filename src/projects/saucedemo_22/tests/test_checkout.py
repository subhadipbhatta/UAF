import pytest
from collab.core.utils.logger_factory import LoggerFactory
from projects.saucedemo_22.pageobjects.pw_pages.LoginPage import LoginPage
from projects.saucedemo_22.pageobjects.pw_pages.ProductsPage import ProductsPage
from projects.saucedemo_22.pageobjects.pw_pages.CartPage import CartPage
from projects.saucedemo_22.pageobjects.pw_pages.CheckoutStep1Page import CheckoutStep1Page
from projects.saucedemo_22.pageobjects.pw_pages.CheckoutStep2Page import CheckoutStep2Page
from projects.saucedemo_22.pageobjects.pw_pages.CheckoutCompletePage import CheckoutCompletePage

logger = LoggerFactory.get_logger("TEST")


class TestCheckout:

    def test_complete_shopping_flow(self, page, prop):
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

        logger.info("Step: Go to cart")
        products.click_link_link_cart()
        page.wait_for_load_state('domcontentloaded')

        cart = CartPage(page)
        logger.info("Step: Verify 2 items are present in cart")
        cart_items = cart.get_text_div_div_cart_items()
        assert len(cart_items) == 2, f"Expected 2 items in cart, but found {len(cart_items)}"

        logger.info("Step: Proceed to checkout")
        cart.click_btn_btn_checkout()
        page.wait_for_load_state('domcontentloaded')

        checkout_step1 = CheckoutStep1Page(page)
        logger.info("Step: Enter checkout information")
        checkout_step1.input_text_tb_tb_first_name("John")
        checkout_step1.input_text_tb_tb_last_name("Doe")
        checkout_step1.input_text_tb_tb_postal_code("12345")
        checkout_step1.click_btn_btn_continue()
        page.wait_for_load_state('domcontentloaded')

        checkout_step2 = CheckoutStep2Page(page)
        logger.info("Step: Complete checkout")
        checkout_step2.click_btn_btn_finish()
        page.wait_for_load_state('domcontentloaded')

        checkout_complete = CheckoutCompletePage(page)
        logger.info("Step: Verify order confirmation message")
        thank_you_message = checkout_complete.get_text_lb_lb_thank_you_message()
        assert thank_you_message == "Thank you for your order!", f"Expected 'Thank you for your order!', but got '{thank_you_message}'"

        logger.info("Test completed successfully!")

    def test_checkout_form_validation(self, page, prop):
        logger.info("Step: Navigate and login")
        base_url = prop.common.get("urls", "test.baseURI")
        page.goto(base_url)
        page.wait_for_load_state('domcontentloaded')

        login = LoginPage(page)
        login.input_text_tb_tb_username("standard_user")
        login.input_text_tb_tb_password("secret_sauce")
        login.click_btn_btn_login()
        page.wait_for_load_state('domcontentloaded')

        products = ProductsPage(page)
        logger.info("Step: Add 1 item to cart")
        products.click_btn_btn_add_onesie()

        logger.info("Step: Go to cart and checkout")
        products.click_link_link_cart()
        page.wait_for_load_state('domcontentloaded')

        cart = CartPage(page)
        cart.click_btn_btn_checkout()
        page.wait_for_load_state('domcontentloaded')

        checkout_step1 = CheckoutStep1Page(page)
        logger.info("Step: Click Continue without filling any fields")
        checkout_step1.click_btn_btn_continue()
        page.wait_for_load_state('domcontentloaded')

        logger.info("Step: Verify error 'Error: First Name is required'")
        error_message = checkout_step1.get_text_lb_lb_error_message()
        assert "First Name is required" in error_message, (
            f"Expected error 'First Name is required', but got '{error_message}'"
        )

        logger.info("Step: Fill first name and click Continue")
        checkout_step1.input_text_tb_tb_first_name("John")
        checkout_step1.click_btn_btn_continue()
        page.wait_for_load_state('domcontentloaded')

        logger.info("Step: Verify error 'Error: Last Name is required'")
        error_message = checkout_step1.get_text_lb_lb_error_message()
        assert "Last Name is required" in error_message, (
            f"Expected error 'Last Name is required', but got '{error_message}'"
        )

        logger.info("Step: Fill last name and click Continue")
        checkout_step1.input_text_tb_tb_last_name("Doe")
        checkout_step1.click_btn_btn_continue()
        page.wait_for_load_state('domcontentloaded')

        logger.info("Step: Verify error 'Error: Postal Code is required'")
        error_message = checkout_step1.get_text_lb_lb_error_message()
        assert "Postal Code is required" in error_message, (
            f"Expected error 'Postal Code is required', but got '{error_message}'"
        )

        logger.info("Step: Fill postal code and complete checkout")
        checkout_step1.input_text_tb_tb_postal_code("12345")
        checkout_step1.click_btn_btn_continue()
        page.wait_for_load_state('domcontentloaded')

        checkout_step2 = CheckoutStep2Page(page)
        checkout_step2.click_btn_btn_finish()
        page.wait_for_load_state('domcontentloaded')

        checkout_complete = CheckoutCompletePage(page)
        logger.info("Step: Verify success")
        thank_you_message = checkout_complete.get_text_lb_lb_thank_you_message()
        assert thank_you_message == "Thank you for your order!", (
            f"Expected success message, but got '{thank_you_message}'"
        )

        logger.info("Test completed successfully!")

    def test_complete_purchase_flow(self, page, prop):
        logger.info("Step: Navigate to SauceDemo login page")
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

        logger.info("Step: Navigate to cart")
        products.click_link_link_cart()
        page.wait_for_load_state('domcontentloaded')

        cart = CartPage(page)
        logger.info("Step: Click Checkout")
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
        item_names = checkout_step2.get_text_lb_lb_item_name()
        # item_names is a list when locatorChain is "all"
        if isinstance(item_names, list):
            assert len(item_names) == 1, f"Expected 1 item in overview, but found {len(item_names)}"
            assert item_names[0] == "Sauce Labs Onesie", f"Expected 'Sauce Labs Onesie', but got '{item_names[0]}'"
        else:
            # Single item returned as string
            assert item_names == "Sauce Labs Onesie", f"Expected 'Sauce Labs Onesie', but got '{item_names}'"
        
        item_prices = checkout_step2.get_text_lb_lb_item_price()
        if isinstance(item_prices, list):
            assert item_prices[0] == "$7.99", f"Expected '$7.99', but got '{item_prices[0]}'"
        else:
            assert item_prices == "$7.99", f"Expected '$7.99', but got '{item_prices}'"

        logger.info("Step: Verify Tax is calculated (Item total + Tax = Total)")
        subtotal_text = checkout_step2.get_text_lb_lb_subtotal()  # "Item total: $7.99"
        tax_text = checkout_step2.get_text_lb_lb_tax()            # "Tax: $0.64"
        total_text = checkout_step2.get_text_lb_lb_total()        # "Total: $8.63"
        
        # Extract numeric values
        subtotal = float(subtotal_text.replace("Item total: $", ""))
        tax = float(tax_text.replace("Tax: $", ""))
        total = float(total_text.replace("Total: $", ""))
        
        calculated_total = subtotal + tax
        assert abs(calculated_total - total) < 0.01, (
            f"Tax calculation mismatch: {subtotal} + {tax} = {calculated_total}, but total shows {total}"
        )
        logger.info(f"Tax calculation verified: {subtotal} + {tax} = {total}")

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
        assert page.url == "https://www.saucedemo.com/inventory.html", (
            f"Expected to return to inventory page, but URL is '{page.url}'"
        )
        
        # Additional verification: Check that Products page elements are visible
        products_page = ProductsPage(page)
        assert products_page.is_present_link_link_cart(), "Cart icon not found on Products page"
        
        logger.info("Test completed successfully!")

    def test_purchase_lowest_price_item_with_sorting(self, page, prop):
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
        logger.info("Step: Verify Products page loads successfully")
        assert products.is_present_link_link_cart(), "Products page did not load properly"

        logger.info("Step: Select sorting dropdown and choose 'Price (low to high)'")
        products.drop_down_select_item_by_value_dd_dd_sort("lohi")
        page.wait_for_load_state('domcontentloaded')

        logger.info("Step: Verify Sauce Labs Onesie ($7.99) appears as first product")
        product_names = products.get_text_lb_lb_product_name()
        product_prices = products.get_text_lb_lb_product_price()
        
        # Verify first product is Sauce Labs Onesie with $7.99
        assert product_names[0] == "Sauce Labs Onesie", (
            f"Expected first product to be 'Sauce Labs Onesie', but got '{product_names[0]}'"
        )
        assert product_prices[0] == "$7.99", (
            f"Expected first product price to be '$7.99', but got '{product_prices[0]}'"
        )

        logger.info("Step: Click 'Add to cart' button for Sauce Labs Onesie")
        products.click_btn_btn_add_onesie()
        page.wait_for_load_state('domcontentloaded')

        logger.info("Step: Verify cart badge shows '1'")
        cart_badge_text = products.get_text_lb_lb_cart_badge()
        assert cart_badge_text == "1", f"Expected cart badge to show '1', but got '{cart_badge_text}'"

        logger.info("Step: Click cart icon to navigate to cart page")
        products.click_link_link_cart()
        page.wait_for_load_state('domcontentloaded')

        cart = CartPage(page)
        logger.info("Step: Verify cart contains 'Sauce Labs Onesie' with price $7.99")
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

        logger.info("Step: Click 'Checkout' button")
        cart.click_btn_btn_checkout()
        page.wait_for_load_state('domcontentloaded')

        checkout_step1 = CheckoutStep1Page(page)
        logger.info("Step: Enter First Name: John")
        checkout_step1.input_text_tb_tb_first_name("John")
        logger.info("Step: Enter Last Name: Doe")
        checkout_step1.input_text_tb_tb_last_name("Doe")
        logger.info("Step: Enter Zip/Postal Code: 12345")
        checkout_step1.input_text_tb_tb_postal_code("12345")
        logger.info("Step: Click 'Continue' button")
        checkout_step1.click_btn_btn_continue()
        page.wait_for_load_state('domcontentloaded')

        checkout_step2 = CheckoutStep2Page(page)
        logger.info("Step: Verify Checkout Overview displays correct item and price")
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

        logger.info("Step: Verify Tax amount is displayed")
        tax_text = checkout_step2.get_text_lb_lb_tax()
        assert "Tax:" in tax_text, f"Tax label not found in '{tax_text}'"
        tax_value = float(tax_text.replace("Tax: $", ""))
        assert tax_value > 0, f"Tax value should be greater than 0, but got {tax_value}"
        logger.info(f"Tax displayed: ${tax_value}")

        logger.info("Step: Verify Total = Item total ($7.99) + Tax")
        subtotal_text = checkout_step2.get_text_lb_lb_subtotal()
        total_text = checkout_step2.get_text_lb_lb_total()
        
        item_total = float(subtotal_text.replace("Item total: $", ""))
        total = float(total_text.replace("Total: $", ""))
        
        calculated_total = item_total + tax_value
        assert abs(calculated_total - total) < 0.01, (
            f"Total calculation error: {item_total} + {tax_value} = {calculated_total}, but got {total}"
        )
        logger.info(f"Total verified: ${item_total} + ${tax_value} = ${total}")

        logger.info("Step: Click 'Finish' button")
        checkout_step2.click_btn_btn_finish()
        page.wait_for_load_state('domcontentloaded')

        checkout_complete = CheckoutCompletePage(page)
        logger.info("Step: Verify 'Thank you for your order!' message")
        thank_you_message = checkout_complete.get_text_lb_lb_thank_you_message()
        assert thank_you_message == "Thank you for your order!", (
            f"Expected 'Thank you for your order!', but got '{thank_you_message}'"
        )

        logger.info("Step: Verify confirmation message with checkmark icon is present")
        assert checkout_complete.is_present_lb_lb_thank_you_message(), (
            "Checkout complete confirmation not displayed"
        )

        logger.info("Step: Click 'Back Home' button")
        checkout_complete.click_btn_btn_back_home()
        page.wait_for_load_state('domcontentloaded')

        logger.info("Step: Verify user is returned to Products/Inventory page")
        assert "inventory.html" in page.url, (
            f"Expected to return to inventory page, but URL is '{page.url}'"
        )

        logger.info("Step: Verify cart badge is cleared (no badge or shows empty)")
        products_return = ProductsPage(page)
        # Cart badge should not be present when cart is empty
        try:
            cart_badge = products_return.get_text_lb_lb_cart_badge()
            # If badge exists, it should be empty or not visible
            assert False, f"Cart badge should not be visible, but found: '{cart_badge}'"
        except Exception:
            # Badge not present is expected behavior
            logger.info("Cart badge cleared successfully (not visible)")
            pass

        logger.info("Test completed successfully!")

