Feature: User Login
  As a user
  I want to log into the application
  So that I can access protected features

  Background:
    Given the application is running

  Scenario: Successful login with valid credentials
    Given the user is on the login page
    When the user enters username "tomsmith" and password "SuperSecretPassword!"
    And the user clicks the login button
    Then the user should be redirected to the secure area
    And the user should see a welcome message with their username

  Scenario: Failed login with invalid credentials
    Given the user is on the login page
    When the user enters username "invaliduser" and password "wrongpassword"
    And the user clicks the login button
    Then the user should see an error message "Invalid credentials"
    And the user should remain on the login page

  Scenario: Failed login with empty credentials
    Given the user is on the login page
    When the user clicks the login button without entering credentials
    Then the user should see validation errors for required fields

  Scenario: Successful logout
    Given the user is logged in as "testuser"
    When the user clicks the logout button
    Then the user should be redirected to the login page
    And the user session should be terminated

  Scenario Outline: Login attempts with different user roles
    Given the user is on the login page
    When the user enters username "<username>" and password "<password>"
    And the user clicks the login button
    Then the user should be redirected to the "<expected_page>" page
    And the user should see role-specific content for "<role>"

    Examples:
      | username  | password             | expected_page | role  |
      | tomsmith  | SuperSecretPassword! | secure        | user  |
