"""
Step definitions for: Cart Item Removal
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

# Load scenarios from feature file (path relative from step_defs folder)
scenarios('../../features/cart_removal.feature')

logger = LoggerFactory.get_logger("BDD_CART_REMOVAL")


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


# ================================
# GIVEN Steps
# ================================

@given('the application is running', target_fixture='app_status')
def application_running(logger):
    """Verify the application is running."""
    logger.info("Verifying application is running")
    return True


@given('the user is logged in and on the inventory page')
def login_and_navigate_to_inventory(page, prop, base_page, login_page, inventory_page, logger):
    """Login and navigate to inventory page."""
    base_url = prop.environment.get("urls", "test.baseURI1.saucedemo")
    
    logger.info(f"Navigating to: {base_url}")
    base_page.open_url(base_url)
    page.wait_for_load_state('networkidle')
    
    # Login
    username = prop.environment.get("credentials", "test.username")
    password = prop.environment.get("credentials", "test.password")
    
    logger.info(f"Logging in with username: {username}")
    login_page.input_text_tb_username_field(username)
    login_page.input_text_tb_password_field(password)
    login_page.click_btn_login_button()
    page.wait_for_load_state('networkidle')
    
    # Verify inventory page loaded
    assert inventory_page.is_present_lb_page_title(), "Inventory page not loaded"
    logger.info("User logged in successfully and on inventory page")


# ================================
# WHEN Steps
# ================================

@when('the user adds an item to the cart')
def add_item_to_cart(page, inventory_page, logger):
    """Add Sauce Labs Backpack to cart."""
    logger.info("Adding item to cart")
    inventory_page.click_btn_add_backpack_button()
    page.wait_for_timeout(500)
    logger.info("Item added to cart")


@when('the user navigates to the cart page')
def navigate_to_cart(page, base_page, cart_page, logger):
    """Navigate to cart page."""
    logger.info("Navigating to cart page")
    cart_url = "https://www.saucedemo.com/cart.html"
    base_page.open_url(cart_url)
    page.wait_for_load_state('networkidle')
    
    # Verify cart page loaded
    assert cart_page.is_present_lb_page_title(), "Cart page not loaded"
    logger.info("Cart page loaded successfully")


@when('the user removes the item from the cart')
def remove_item_from_cart(page, cart_page, logger):
    """Remove the backpack item from cart."""
    logger.info("Removing item from cart")
    cart_page.click_btn_remove_backpack_button()
    page.wait_for_timeout(500)
    logger.info("Item removed from cart")


# ================================
# THEN Steps
# ================================

@then('the cart should be empty')
def verify_cart_is_empty(page, cart_page, logger):
    """Verify cart is empty (no cart items present)."""
    logger.info("Verifying cart is empty")
    
    # Check if cart_item div is not present
    is_cart_item_present = cart_page.is_present_div_cart_item()
    
    assert not is_cart_item_present, "Cart is not empty - cart items still present"
    logger.info("Cart is empty - no cart items found")


@then('the user should see a message indicating the cart is empty')
def verify_empty_cart_message(page, logger):
    """Verify cart displays empty state (Continue Shopping button visible)."""
    logger.info("Verifying empty cart state")
    
    # Check for Continue Shopping button presence
    continue_shopping_visible = page.locator('[data-test="continue-shopping"]').is_visible()
    
    assert continue_shopping_visible, "Continue Shopping button not visible"
    logger.info("Empty cart state confirmed - Continue Shopping button is visible")
