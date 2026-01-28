Feature: Salesforce Health CRM Patient Management
  As a healthcare administrator
  I want to manage patient records and care plans in Salesforce Health Cloud
  So that I can provide coordinated care to patients

  Background:
    Given I am on the Salesforce login page

  @smoke @patient_creation
  Scenario: Create a new patient account and verify in list
    When I login to Salesforce with username "amit_mittal-qpmg@force.com" and password "epam@1234"
    Then I should be logged into Salesforce successfully
    When I navigate to Accounts list
    Then I should see the Accounts list page
    When I click the New button to create a patient
    Then I should see the record type selection page
    When I select "Household" account type
    And I click Next button
    Then I should see the new patient form
    When I enter account name "John Doe"
    And I enter phone "555-0100"
    And I enter billing street "123 Main St"
    And I enter billing city "New York"
    And I save the patient account
    Then the patient "John Doe" should be created successfully
    When I navigate back to Accounts list
    Then I should see "John Doe" in the accounts list
    When I search for "John Doe" in the patient list
    And I open the "John Doe" patient record
    Then I should be on the John Doe patient detail page

  @care_plan @requires_investigation
  Scenario: Create care plan for existing patient (Requires Investigation)
    # Note: Care Plan steps require additional configuration or investigation
    # Steps 14-23 from the original scenario need Health Cloud Care Plan setup
    When I login to Salesforce with username "amit_mittal-qpmg@force.com" and password "epam@1234"
    And I navigate to Accounts list
    And I search for "John Doe" in the patient list
    And I open the "John Doe" patient record
    # TODO: Investigate Care Plan creation workflow in this Salesforce org
    # The following steps may require:
    # - Care Plan related list configuration
    # - Health Cloud specific permissions
    # - Person Account record type instead of Household
