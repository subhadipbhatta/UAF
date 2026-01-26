Feature: SauceDemo Complete Checkout Flow
  As a customer
  I want to complete an end-to-end purchase
  So that I can verify the checkout process

  Background:
    Given the application is running

  Scenario: Complete checkout with multiple items
    Given the user is on the SauceDemo login page
    When the user logs in with username "standard_user" and password "secret_sauce"
    And the user adds "Sauce Labs Backpack" to the cart
    And the user adds "Sauce Labs Bike Light" to the cart
    And the user goes to the cart
    Then the cart should contain 2 items
    When the user proceeds to checkout
    And the user enters first name "John", last name "Doe", and postal code "12345"
    And the user completes the checkout
    Then the user should see "Thank you for your order!"
