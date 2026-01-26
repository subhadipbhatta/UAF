Feature: SauceDemo Complete Checkout Flow
  As a customer
  I want to complete an end-to-end purchase
  So that I can verify the entire checkout process works correctly

  Background:
    Given the application is running

  Scenario: Complete checkout with multiple items
    Given the user is on the SauceDemo login page
    When the user logs in with valid credentials
    Then the user should be on the inventory page
    When the user adds Sauce Labs Backpack to the cart
    And the user adds Sauce Labs Bike Light to the cart
    Then the shopping cart should show 2 items
    When the user navigates to the shopping cart
    Then the cart should contain Sauce Labs Backpack
    And the cart should contain Sauce Labs Bike Light
    When the user proceeds to checkout
    And the user enters checkout information
      | firstName | lastName | postalCode |
      | John      | Doe      | 12345      |
    And the user continues to the overview page
    Then the user should see the order summary
    And the item total should be "$39.98"
    When the user finishes the checkout
    Then the user should see "Thank you for your order!"
