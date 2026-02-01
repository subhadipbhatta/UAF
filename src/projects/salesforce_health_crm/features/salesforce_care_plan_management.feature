Feature: Salesforce Health Cloud Care Plan Management
  As a healthcare provider
  I want to create and manage care plans for patients
  So that I can track patient treatment and recovery

  Background:
    Given the user is logged into Salesforce Health Cloud

  Scenario: Create patient and care plan with activities
    # Patient Creation (Steps 1-10)
    Given the user navigates to Accounts list
    When the user clicks the New button to create patient
    And the user selects "Person Account" record type
    And the user enters first name "John" and last name "Doe"
    And the user enters email "john.doe@example.com"
    And the user enters phone "555-0100"
    And the user enters street address "123 Main St"
    And the user enters city "New York"
    And the user clicks Save button
    Then the patient account should be saved successfully

    # Patient Verification (Steps 11-13)
    When the user navigates to Accounts list
    Then the patient "John Doe" should appear in accounts list
    When the user searches for "John Doe" in patient list
    And the user opens the patient record "John Doe"

    # Care Plan Creation (Steps 14-20)
    When the user clicks to create Care Plan
    And the user enters care plan name "Post-Surgery Recovery"
    And the user adds care activity "Physical Therapy - 3x/week"
    And the user adds care activity "Medication Management"
    And the user sets care plan status to "Active"
    And the user saves the care plan
    Then the care plan should appear in patient's record

    # Dashboard Verification (Steps 21-23)
    When the user navigates to home dashboard
    Then the patient "John Doe" should appear in recent records
    And the care plan "Post-Surgery Recovery" should be listed in active care plans widget
