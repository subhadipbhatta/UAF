Feature: UI and API Integration Testing
  As a QA engineer
  I want to test UI and API together
  So that I can verify end-to-end functionality

  Background:
    Given the application is running
    And the API client is initialized

  @skip @requires_user_management_app
  Scenario: Verify UI displays API data correctly
    Given I fetch user data from API for user id 1
    When I navigate to the user profile page for that user
    Then the UI should display the user name from API
    And the UI should display the user email from API
    And the UI should display all user details matching API response

  @skip @requires_user_management_app
  Scenario: Create user via API and verify in UI
    Given I create a new user via API with name "UI Test User" and email "uitest@example.com"
    And the user creation is successful
    When I navigate to the users list page in UI
    And I search for user "UI Test User"
    Then the user should appear in the search results
    And the user details should match the API created data

  @skip @requires_user_management_app
  Scenario: Update user in UI and verify via API
    Given the user is logged in as "testuser"
    And I navigate to the user profile edit page
    When I update the user name to "Updated Name"
    And I save the changes in UI
    Then the UI should show a success message
    And I verify via API that the user name is "Updated Name"
    And the API response should have the updated timestamp

  @skip @requires_user_management_app
  Scenario: Delete user via API and verify in UI
    Given I create a test user via API with name "Delete Test User"
    And I fetch the created user id
    When I delete the user via API using the user id
    Then the API should confirm deletion
    And I navigate to the users list page in UI
    And the deleted user should not appear in the list

  Scenario: Login via API and reuse session in UI
    Given I authenticate via API with username "testuser" and password "password123"
    And I extract the authentication token
    When I open a new browser with the API session
    And I navigate to the protected dashboard page
    Then I should be able to access the dashboard without additional login
    And the dashboard should display user-specific data

  @skip @requires_user_management_app
  Scenario: Submit form in UI and validate data via API
    Given the user is logged in as "testuser"
    When I navigate to the data submission form
    And I fill in the form with title "Test Submission" description "This is a test entry" and category "Testing"
    And I submit the form
    Then the UI should show submission confirmation
    And I fetch the submitted data via API
    And the API should return the submitted data
    And all form fields should match in the API response

  @skip @requires_user_management_app
  Scenario: Verify API data updates reflect in UI real-time
    Given the user is logged in and viewing the dashboard
    And I note the current data count on dashboard
    When I create 3 new entries via API
    And I refresh the dashboard page
    Then the data count should be increased by 3
    And the new entries should be visible on the dashboard

  @skip @requires_user_management_app
  Scenario: Handle API errors gracefully in UI
    Given the user is logged in as "testuser"
    When I simulate an API failure by providing invalid endpoint
    And I attempt to load data in UI
    Then the UI should display a user-friendly error message
    And the UI should provide options to retry or go back
    And no uncaught errors should appear in the console

  @skip @requires_user_management_app
  Scenario: Parallel UI and API operations
    Given I am performing data operations
    When I create 5 users via API in parallel
    And I simultaneously navigate to users list in UI
    Then the UI should eventually display all 5 new users
    And the data consistency should be maintained
    And no race conditions should occur

  @skip @requires_user_management_app
  Scenario Outline: Cross-verify CRUD operations between UI and API
    Given the user is logged in as "testuser"
    When I <action> a resource with name "<resource_name>" via <method>
    Then I verify the <action> via the alternate <verification_method>
    And the data should be consistent across both UI and API

    Examples:
      | action | resource_name  | method | verification_method |
      | create | Test Resource1 | API    | UI                  |
      | create | Test Resource2 | UI     | API                 |
      | update | Test Resource1 | API    | UI                  |
      | update | Test Resource2 | UI     | API                 |
      | delete | Test Resource1 | API    | UI                  |
      | delete | Test Resource2 | UI     | API                 |
