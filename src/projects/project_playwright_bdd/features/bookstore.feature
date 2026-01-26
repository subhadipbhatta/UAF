Feature: DemoQA BookStore
  As a user
  I want to browse and search books in the DemoQA BookStore
  So that I can find books of interest and view their details

  Background:
    Given the application is running

  Scenario: Verify books table is displayed with at least 5 books
    Given the user is on the BookStore page
    Then the books table should be displayed
    And the table should contain at least 5 books
    And the table should have columns Image, Title, Author, and Publisher

  Scenario: Search for JavaScript books
    Given the user is on the BookStore page
    When the user searches for "JavaScript" in the search box
    Then the filtered results should contain only books with "JavaScript" in title
    And all visible book titles should contain "JavaScript"

  Scenario: View book details
    Given the user is on the BookStore page
    When the user clicks on the first book to view details
    Then the book details page should be displayed
    And the book details page should show the title
    And the book details page should show the author
    And the book details page should show the publisher
    And the book details page should show the ISBN

  Scenario: Navigate back to books list after viewing details
    Given the user is on the BookStore page
    When the user clicks on the first book to view details
    And the user navigates back to the books list
    Then the books table should be displayed
    And all books should be displayed again

  Scenario: Clear search and verify all books displayed
    Given the user is on the BookStore page
    When the user searches for "JavaScript" in the search box
    Then the filtered results should contain only books with "JavaScript" in title
    When the user clears the search box
    Then all books should be displayed again
    And the table should contain at least 5 books

  Scenario Outline: Search for books by keyword
    Given the user is on the BookStore page
    When the user searches for "<keyword>" in the search box
    Then the filtered results should contain books matching "<keyword>"

    Examples:
      | keyword     |
      | JavaScript  |
      | Git         |
      | ECMAScript  |

  Scenario: Verify book table headers
    Given the user is on the BookStore page
    Then the table should display "Image" header
    And the table should display "Title" header
    And the table should display "Author" header
    And the table should display "Publisher" header
