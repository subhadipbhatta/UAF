@saucedemo @regression
Feature: SauceDemo Checkout
  End-to-end checkout flow for SauceDemo application including login, adding items to cart, and completing the purchase

  @checkout @e2e @smoke
  Scenario: Complete checkout flow with multiple items
    Given the user is on the SauceDemo login page at "https://www.saucedemo.com"
    When the user logs in with username "standard_user" and password "secret_sauce"
    And the user adds "Sauce Labs Backpack" to the cart
    And the user adds "Sauce Labs Bike Light" to the cart
    And the user navigates to the cart
    And the user proceeds to checkout
    And the user enters first name "John", last name "Doe", and postal code "12345"
    And the user completes the checkout
    Then the cart should display 2 items
    And the confirmation message "Thank you for your order!" should be displayed
