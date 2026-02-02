Feature: Salesforce Health Cloud Patient Management
  As a Health Cloud user
  I want to manage patient accounts
  So that I can provide effective healthcare services

  Background:
    Given the user is on the Salesforce login page

  Scenario: Create patient and verify in accounts list
    # Login steps
    When the user enters username "pawankumar_singh_hc1@epam.com"
    And the user enters password "epam@1234"
    And the user clicks the login button
    And the user waits for MFA verification if required
    
    # Navigate to Accounts
    And the user clicks the app launcher button
    And the user searches for "Accounts" in app launcher
    And the user selects "Accounts" from the search results
    
    # Create new patient
    And the user clicks the new button on accounts list
    And the user selects "Person Account" record type
    And the user clicks the next button
    
    # Fill patient details
    And the user enters first name "Johny"
    And the user enters last name "Doe"
    And the user enters email "johny.doe@example.com"
    And the user enters phone "555-0100"
    And the user enters billing street "123 Main St"
    And the user enters billing city "New York"
    And the user clicks the save button
    
    # Verify patient created
    Then the user should see the patient detail page
    And the patient name should be displayed as "Johny Doe"
    And the phone number should be displayed
    And the email should be displayed
