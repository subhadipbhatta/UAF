Feature: Salesforce Health Cloud Care Plan Management
  As a healthcare coordinator
  I want to create and manage care plans for patients in Salesforce Health Cloud
  So that I can provide comprehensive care management

  Background:
    Given the Salesforce Health Cloud application is running

  Scenario: Create Post-Surgery Recovery Care Plan for Patient John Doe
    Given the user is on the Salesforce login page
    When the user logs in with username "amit_mittal-qpmg@force.com" and password "epam@1234"
    Then the user should be logged into Salesforce Health Cloud
    When the user navigates to Accounts list
    Then the Accounts list page should be displayed
    When the user searches for patient "John Doe" in the accounts list
    Then patient "John Doe" should appear in the search results
    When the user opens the John Doe patient record
    Then the patient detail page for "John Doe" should be displayed
    And the patient card should show patient name "John Doe"
    And the patient card should show phone "555-0100"
    And the patient card should show email "john.doe@example.com"
    When the user clicks on More Tabs
    And the user selects Care Plan from the menu
    Then the Care Plan tab should be displayed
    When the user clicks New Care Plan button
    Then the Create a Care Plan dialog should be displayed
    When the user selects Care Plan Templates method
    And the user clicks Next in the creation dialog
    Then the Select care plan templates page should be displayed
    When the user selects a care plan template
    And the user clicks Next to proceed to components
    Then the Select Care Plan Components page should be displayed
    When the user enters care plan name "Post-Surgery Recovery"
    And the user saves the care plan
    Then the care plan "Post-Surgery Recovery" should be created successfully
    And the care plan should have Status "Active"
    When the user navigates to Home dashboard
    Then the Home dashboard should be displayed
    And the Recent Records section should be visible
    And the care plan creation confirmation should appear in the feed
    And care plan tasks should appear in Today's Tasks
