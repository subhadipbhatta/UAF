Feature: DemoQA BookStore Search and Navigation
  As a user
  I want to search for books and view their details
  So that I can find and explore book information

  Background:
    Given the application is running

  Scenario: Search for JavaScript books and verify filtered results
    Given the user is on the BookStore page
    Then the user should see all books displayed in the table
    When the user searches for "JavaScript"
    Then the user should see filtered results containing "JavaScript"
    And the table should show 4 JavaScript books
    When the user clears the search box
    Then the user should see all 8 books displayed again
