Feature: User Management API
  As an API consumer
  I want to perform CRUD operations on users
  So that I can manage user data effectively

  Background:
    Given the API base URL is configured
    And the API client is initialized

  Scenario: Get all users
    When I send a GET request to "/users" endpoint
    Then the response status code should be 200
    And the response should contain a list of users
    And each user should have required fields "id", "name", "email"

  Scenario: Get specific user by ID
    When I send a GET request to "/users/1" endpoint
    Then the response status code should be 200
    And the response should contain user data
    And the user should have id 1
    And the user should have a valid email format

  Scenario: Create a new user
    Given I have user data:
      | field    | value                |
      | name     | John Doe             |
      | email    | john.doe@example.com |
      | username | johndoe              |
    When I send a POST request to "/users" endpoint with the user data
    Then the response status code should be 201
    And the response should contain the created user
    And the created user should have an id
    And the created user name should be "John Doe"

  Scenario: Update an existing user
    Given a user with id 1 exists
    And I have updated user data:
      | field | value                  |
      | name  | Jane Smith Updated     |
      | email | jane.updated@example.com |
    When I send a PUT request to "/users/1" endpoint with the updated data
    Then the response status code should be 200
    And the response should contain the updated user
    And the updated user name should be "Jane Smith Updated"

  Scenario: Partially update a user
    Given a user with id 1 exists
    When I send a PATCH request to "/users/1" endpoint with field "email" value "newemail@example.com"
    Then the response status code should be 200
    And the user email should be updated to "newemail@example.com"

  Scenario: Delete a user
    Given a user with id 1 exists
    When I send a DELETE request to "/users/1" endpoint
    Then the response status code should be 200
    And the user should be marked as deleted

  Scenario: Get non-existent user returns 404
    When I send a GET request to "/users/99999" endpoint
    Then the response status code should be 404

  Scenario: Search users with query parameters
    When I send a GET request to "/users" with query parameters:
      | parameter | value     |
      | name      | Leanne    |
    Then the response status code should be 200
    And the response should contain filtered users
    And all returned users should have name containing "Leanne"

  Scenario Outline: Validate user creation with different data
    Given I have user data with name "<name>" and email "<email>"
    When I send a POST request to "/users" endpoint with the user data
    Then the response status code should be <status_code>
    And the response should indicate "<result>"

    Examples:
      | name          | email                    | status_code | result  |
      | Valid User    | valid@example.com        | 201         | success |
      | Another User  | another@test.com         | 201         | success |
      | Test User     | test.user@company.org    | 201         | success |
