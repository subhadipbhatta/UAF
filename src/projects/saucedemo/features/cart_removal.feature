Feature: Cart Item Removal
  As a customer
  I want to remove items from my cart
  So that I can adjust my order before checkout

  Background:
    Given the application is running

  Scenario: Remove item from cart and verify cart is updated
    Given the user is logged in and on the inventory page
    When the user adds an item to the cart
    And the user navigates to the cart page
    And the user removes the item from the cart
    Then the cart should be empty
    And the user should see a message indicating the cart is empty
