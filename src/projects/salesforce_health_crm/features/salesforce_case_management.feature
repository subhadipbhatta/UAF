Feature: Salesforce Health CRM Case Management
  As a healthcare administrator
  I want to manage support cases for patient accounts in Salesforce Health Cloud
  So that I can track and resolve patient inquiries and issues

  Background:
    Given I am on the Salesforce login page

  @smoke @case_management
  Scenario: Create and manage a support case for patient
    When I login to Salesforce with username "amit_mittal-qpmg@force.com" and password "epam@1234"
    Then I should be logged into Salesforce successfully
    When I navigate to Accounts list
    And I search for "John Doe" in the patient list
    And I open the "John Doe" patient record
    Then I should be on the patient detail page
    When I click on "Related" tab
    And I click New button in Cases section
    Then I should see the case record type selection page
    When I select "Home Health" case type
    And I click Next button
    Then I should see the new case form
    When I enter case subject "Billing Question"
    And I verify status is "New"
    And I verify priority is "Medium"
    And I verify case origin is "Phone"
    And I enter case description "Patient needs clarification on recent billing statement"
    And I save the case
    Then the case should be created successfully
    And I should see the case number
    When I click Edit button on case
    And I update priority to "High"
    And I enter internal comments "Escalating due to urgency"
    And I save the case changes
    Then the case priority should be updated to "High"
    When I click Edit button on case
    And I update status to "Closed"
    And I save the case changes
    Then the case status should be "Closed"
    And the case should have a closed date
