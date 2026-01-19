@httpbin @integration @ui @api
Feature: HTTPBin UI and API Integration Testing
  Demonstrates combined UI and API testing using httpbin.org
  Uses Page Objects and API Objects following framework patterns.

  Background:
    Given the HTTPBin application is initialized

  @httpbin @smoke @ui
  Scenario: Submit pizza order form via UI
    Given I am on the HTTPBin forms page
    When I fill the pizza order form:
      | field    | value          |
      | customer | John Doe       |
      | size     | medium         |
      | toppings | bacon, cheese  |
    And I submit the order
    Then I should see the form submission response
    And the response should contain customer name "John Doe"

  @httpbin @api @smoke
  Scenario: Verify GET request via API
    When I send a GET request via HTTPBin API
    Then the API response status should be 200
    And the response should contain request headers

  @httpbin @api
  Scenario: Verify POST request with JSON data via API
    When I send a POST request with JSON data:
      | name  | Test User        |
      | email | test@example.com |
    Then the API response status should be 200
    And the response should echo the posted JSON data

  @httpbin @api
  Scenario: Verify PUT request via API
    When I send a PUT request with JSON data:
      | id   | 1            |
      | name | Updated User |
    Then the API response status should be 200
    And the response should echo the updated data

  @httpbin @api
  Scenario: Verify DELETE request via API
    When I send a DELETE request via HTTPBin API
    Then the API response status should be 200

  @httpbin @api
  Scenario: Verify query parameters are echoed
    When I send a GET request with query params:
      | foo | bar |
      | baz | qux |
    Then the API response status should be 200
    And the response should contain query args "foo" and "baz"

  @httpbin @integration
  Scenario: Verify UUID from API and UI accessibility
    When I fetch a UUID from HTTPBin API
    Then the API response status should be 200
    And the UUID should be a valid format
    When I navigate to HTTPBin homepage
    Then the page should be accessible

  @httpbin @api
  Scenario: Verify HTML response from API
    When I request HTML content from HTTPBin API
    Then the API response status should be 200
    And the content type should be "text/html"
    And the response should contain valid HTML

  @httpbin @api
  Scenario: Verify cookies via API
    When I set a cookie "session_id" with value "abc123" via API
    Then the API response status should be 200
    When I get all cookies via API
    Then the cookies should contain "session_id" with value "abc123"

  @httpbin @api
  Scenario: Verify image endpoint via API
    When I request a PNG image from HTTPBin API
    Then the API response status should be 200
    And the content type should be "image/png"

  @httpbin @api
  Scenario: Verify base64 decode via API
    When I decode base64 string "SGVsbG8gV29ybGQh" via API
    Then the API response status should be 200
    And the decoded text should be "Hello World!"

  @httpbin @api
  Scenario: Verify redirect handling via API
    When I request 3 redirects via HTTPBin API
    Then the final response status should be 200
    And the final URL should contain "/get"

  @httpbin @api
  Scenario: Verify delayed response via API
    When I request a 2 second delayed response via API
    Then the API response status should be 200
    And the response time should be at least 2 seconds

  @httpbin @api
  Scenario: Request specific status code via API
    When I request status code 404 via API
    Then the API response status should be 404

  @httpbin @integration @ui
  Scenario: Verify form is ready for input
    Given I am on the HTTPBin forms page
    Then the form should be loaded
    And the customer name field should be visible
    And the submit button should be visible

  @httpbin @api
  Scenario: Verify user agent via API
    When I fetch user agent from HTTPBin API
    Then the API response status should be 200
    And the user agent should not be empty
