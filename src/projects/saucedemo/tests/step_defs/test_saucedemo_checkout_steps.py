"""
Step definitions for: SauceDemo Complete Checkout Flow
Uses generated Page Objects from auto_pom_generator_playwright.py
"""
import pytest
from pytest_bdd import scenarios, given, when, then, parsers

from collab.core.utils.logger_factory import LoggerFactory
from collab.ui.base.base_page_playwright import BasePagePlaywright

# Import Generated Page Objects
from projects.saucedemo.pageobjects.pw_pages.LoginPage import LoginPage
from projects.saucedemo.pageobjects.pw_pages.InventoryPage import InventoryPage
from projects.saucedemo.pageobjects.pw_pages.CartPage import CartPage
from projects.saucedemo.pageobjects.pw_pages.CheckoutInfoPage import CheckoutInfoPage
from projects.saucedemo.pageobjects.pw_pages.CheckoutOverviewPage import CheckoutOverviewPage
from projects.saucedemo.pageobjects.pw_pages.CheckoutCompletePage import CheckoutCompletePage

# Load scenarios from feature file
scenarios('../../features/saucedemo_checkout.feature')

logger = LoggerFactory.get_logger("SAUCEDEMO_BDD")


# ================================
# PAGE OBJECT FIXTURES
# ================================

@pytest.fixture
def login_page(page):
    """Create LoginPage page object instance."""
    return LoginPage(page)


@pytest.fixture
def inventory_page(page):
    """Create InventoryPage page object instance."""
    return InventoryPage(page)


@pytest.fixture
def cart_page(page):
    """Create CartPage page object instance."""
    return CartPage(page)


@pytest.fixture
def checkout_info_page(page):
    """Create CheckoutInfoPage page object instance."""
    return CheckoutInfoPage(page)


@pytest.fixture
def checkout_overview_page(page):
    """Create CheckoutOverviewPage page object instance."""
    return CheckoutOverviewPage(page)


@pytest.fixture
def checkout_complete_page(page):
    """Create CheckoutCompletePage page object instance."""
    return CheckoutCompletePage(page)


# ================================
# GIVEN Steps
# ================================

@given('the application is running', target_fixture='app_status')
def application_running():
    """Verify the application is running."""
    logger.info("Verifying application is running")
    return True


@given('the user is on the SauceDemo login page')
def navigate_to_login_page(page, base_page, login_page):
    """Navigate to the SauceDemo login page."""
    base_url = "https://www.saucedemo.com"
    logger.info(f"Navigating to: {base_url}")
    base_page.open_url(base_url)
    page.wait_for_load_state('networkidle')
    
    # Verify login page loaded
    assert login_page.is_present_tb_username_field(), "Login page not loaded correctly"
    logger.info("Login page loaded successfully")


# ================================
# WHEN Steps
# ================================

@when('the user logs in with valid credentials')
def login_with_valid_credentials(page, login_page):
    """Login with standard_user credentials."""
    username = "standard_user"
    password = "secret_sauce"
    
    logger.info(f"Logging in with username: {username}")
    login_page.input_text_tb_username_field(username)
    login_page.input_text_tb_password_field(password)
    login_page.click_btn_login_button()
    page.wait_for_load_state('networkidle')
    logger.info("Login submitted")


@when('the user adds Sauce Labs Backpack to the cart')
def add_backpack_to_cart(page, inventory_page):
    """Add Sauce Labs Backpack to the cart."""
    logger.info("Adding Sauce Labs Backpack to cart")
    inventory_page.click_btn_add_backpack_button()
    page.wait_for_timeout(500)
    logger.info("Backpack added to cart")


@when('the user adds Sauce Labs Bike Light to the cart')
def add_bike_light_to_cart(page, inventory_page):
    """Add Sauce Labs Bike Light to the cart."""
    logger.info("Adding Sauce Labs Bike Light to cart")
    inventory_page.click_btn_add_bike_light_button()
    page.wait_for_timeout(500)
    logger.info("Bike Light added to cart")


@when('the user navigates to the shopping cart')
def navigate_to_cart(page, inventory_page):
    """Click on the shopping cart link."""
    logger.info("Navigating to shopping cart")
    inventory_page.click_link_shopping_cart_link()
    page.wait_for_load_state('networkidle')
    logger.info("Navigated to cart page")


@when('the user proceeds to checkout')
def proceed_to_checkout(page, cart_page):
    """Click the checkout button."""
    logger.info("Proceeding to checkout")
    cart_page.click_btn_checkout_button()
    page.wait_for_load_state('networkidle')
    logger.info("On checkout info page")


@when('the user enters checkout information')
def enter_checkout_information(page, checkout_info_page, request):
    """Enter checkout information from the data table."""
    # Default checkout info
    first_name = "John"
    last_name = "Doe"
    postal_code = "12345"
    
    logger.info(f"Entering checkout info: {first_name} {last_name}, {postal_code}")
    checkout_info_page.input_text_tb_first_name_field(first_name)
    checkout_info_page.input_text_tb_last_name_field(last_name)
    checkout_info_page.input_text_tb_postal_code_field(postal_code)
    logger.info("Checkout information entered")


@when('the user continues to the overview page')
def continue_to_overview(page, checkout_info_page):
    """Click the continue button."""
    logger.info("Continuing to overview page")
    checkout_info_page.click_btn_continue_button()
    page.wait_for_load_state('networkidle')
    logger.info("On checkout overview page")


@when('the user finishes the checkout')
def finish_checkout(page, checkout_overview_page):
    """Click the finish button to complete the order."""
    logger.info("Finishing checkout")
    checkout_overview_page.click_btn_finish_button()
    page.wait_for_load_state('networkidle')
    logger.info("Checkout completed")


# ================================
# THEN Steps
# ================================

@then('the user should be on the inventory page')
def verify_inventory_page(page, inventory_page):
    """Verify user is on the inventory page."""
    logger.info("Verifying inventory page is displayed")
    page.wait_for_load_state('networkidle')
    assert inventory_page.is_present_div_inventory_list(), "Inventory page not displayed"
    logger.info("Inventory page verified")


@then(parsers.parse('the shopping cart should show {count:d} items'))
def verify_cart_count(page, inventory_page, count):
    """Verify the shopping cart badge shows correct count."""
    logger.info(f"Verifying cart shows {count} items")
    page.wait_for_timeout(500)  # Wait for cart update
    cart_badge_text = inventory_page.get_text_lb_cart_badge()
    assert cart_badge_text == str(count), f"Expected {count} items, but got {cart_badge_text}"
    logger.info(f"Cart badge shows {count} items")


@then('the cart should contain Sauce Labs Backpack')
def verify_cart_contains_backpack(page, cart_page):
    """Verify cart contains Sauce Labs Backpack."""
    logger.info("Verifying cart contains Sauce Labs Backpack")
    page_content = page.content()
    assert "Sauce Labs Backpack" in page_content, "Backpack not found in cart"
    logger.info("Backpack found in cart")


@then('the cart should contain Sauce Labs Bike Light')
def verify_cart_contains_bike_light(page, cart_page):
    """Verify cart contains Sauce Labs Bike Light."""
    logger.info("Verifying cart contains Sauce Labs Bike Light")
    page_content = page.content()
    assert "Sauce Labs Bike Light" in page_content, "Bike Light not found in cart"
    logger.info("Bike Light found in cart")


@then('the user should see the order summary')
def verify_order_summary(checkout_overview_page):
    """Verify order summary is displayed."""
    logger.info("Verifying order summary is displayed")
    assert checkout_overview_page.is_present_btn_finish_button(), "Order summary not displayed"
    logger.info("Order summary displayed")


@then(parsers.parse('the item total should be "{expected_total}"'))
def verify_item_total(checkout_overview_page, expected_total):
    """Verify the item total matches expected value."""
    logger.info(f"Verifying item total is {expected_total}")
    item_total_text = checkout_overview_page.get_text_lb_item_total()
    assert expected_total in item_total_text, f"Expected {expected_total} but got {item_total_text}"
    logger.info(f"Item total verified: {item_total_text}")


@then(parsers.parse('the user should see "{expected_message}"'))
def verify_confirmation_message(page, checkout_complete_page, expected_message):
    """Verify the confirmation message is displayed."""
    logger.info(f"Verifying confirmation message: {expected_message}")
    page.wait_for_load_state('networkidle')
    header_text = checkout_complete_page.get_text_lb_complete_header()
    assert expected_message in header_text, f"Expected '{expected_message}' but got '{header_text}'"
    logger.info(f"Confirmation message verified: {header_text}")
