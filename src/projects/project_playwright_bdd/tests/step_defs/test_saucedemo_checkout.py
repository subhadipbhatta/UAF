"""
Step definitions for: SauceDemo Checkout
Feature file: saucedemo_checkout.feature
Implements end-to-end checkout flow with Playwright automation.
"""

import pytest
from pytest_bdd import given, when, then, parsers, scenarios

# Link to feature file
scenarios("../features/saucedemo_checkout.feature")


@given(parsers.parse('the user is on the SauceDemo login page at "{url}"'))
def the_user_is_on_the_saucedemo_login_page(page, logger, url):
    """Navigate to the SauceDemo login page."""
    logger.info(f"Navigating to SauceDemo login page: {url}")
    page.goto(url)
    page.wait_for_load_state("networkidle")
    assert page.locator("#login-button").is_visible(), "Login page not loaded"
    logger.info("Login page loaded successfully")


@when(parsers.parse('the user logs in with username "{username}" and password "{password}"'))
def the_user_logs_in(page, logger, username, password):
    """Login with provided credentials."""
    logger.info(f"Logging in with username: {username}")
    page.locator("#user-name").fill(username)
    page.locator("#password").fill(password)
    page.locator("#login-button").click()
    page.wait_for_load_state("networkidle")
    assert page.url.endswith("/inventory.html"), "Login failed - not redirected to inventory"
    logger.info("Login successful")


@when(parsers.parse('the user adds "{product_name}" to the cart'))
def the_user_adds_product_to_cart(page, logger, product_name):
    """Add a product to the cart by name."""
    logger.info(f"Adding product to cart: {product_name}")
    # Convert product name to data-test attribute format
    product_id = product_name.lower().replace(" ", "-")
    add_button = page.locator(f'[data-test="add-to-cart-{product_id}"]')
    add_button.click()
    logger.info(f"Product '{product_name}' added to cart")


@when("the user navigates to the cart")
def the_user_navigates_to_cart(page, logger):
    """Navigate to the shopping cart."""
    logger.info("Navigating to cart")
    page.locator(".shopping_cart_link").click()
    page.wait_for_load_state("networkidle")
    assert page.url.endswith("/cart.html"), "Not on cart page"
    logger.info("Cart page loaded")


@then("the cart should display 2 items")
def the_cart_should_display_items(page, logger):
    """Verify the cart has the expected number of items."""
    logger.info("Verifying cart item count")
    cart_items = page.locator(".cart_item")
    item_count = cart_items.count()
    assert item_count == 2, f"Expected 2 items in cart, found {item_count}"
    logger.info(f"Cart contains {item_count} items as expected")


@when("the user proceeds to checkout")
def the_user_proceeds_to_checkout(page, logger):
    """Click checkout button."""
    logger.info("Proceeding to checkout")
    page.locator('[data-test="checkout"]').click()
    page.wait_for_load_state("networkidle")
    assert page.url.endswith("/checkout-step-one.html"), "Not on checkout page"
    logger.info("Checkout page loaded")


@when(parsers.parse('the user enters first name "{first_name}", last name "{last_name}", and postal code "{postal_code}"'))
def the_user_enters_checkout_info(page, logger, first_name, last_name, postal_code):
    """Enter checkout information."""
    logger.info(f"Entering checkout info: {first_name} {last_name}, {postal_code}")
    page.locator('[data-test="firstName"]').fill(first_name)
    page.locator('[data-test="lastName"]').fill(last_name)
    page.locator('[data-test="postalCode"]').fill(postal_code)
    page.locator('[data-test="continue"]').click()
    page.wait_for_load_state("networkidle")
    logger.info("Checkout info entered")


@when("the user completes the checkout")
def the_user_completes_checkout(page, logger):
    """Complete the checkout by clicking Finish."""
    logger.info("Completing checkout")
    page.locator('[data-test="finish"]').click()
    page.wait_for_load_state("networkidle")
    assert page.url.endswith("/checkout-complete.html"), "Checkout not completed"
    logger.info("Checkout completed")


@then(parsers.parse('the confirmation message "{message}" should be displayed'))
def the_confirmation_message_displayed(page, logger, message):
    """Verify the confirmation message is displayed."""
    logger.info(f"Verifying confirmation message: {message}")
    complete_header = page.locator(".complete-header")
    assert complete_header.is_visible(), "Confirmation header not visible"
    actual_message = complete_header.inner_text()
    assert message.upper() in actual_message.upper(), f"Expected '{message}', got '{actual_message}'"
    logger.info("Confirmation message verified successfully")

