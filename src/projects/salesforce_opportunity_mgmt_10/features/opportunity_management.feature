Feature: Salesforce Opportunity Management
  As a Salesforce user
  I want to create and manage contacts and opportunities
  So that I can track customer interactions and sales pipeline

  Scenario: Create Contact and Opportunity then Delete Both
    Given I am logged into Salesforce with username "amit_mittal-qpmg@force.com" and password "epam@1234"
    
    # Contact Creation
    When I navigate to Contacts tab
    And I click New button on Contacts page
    And I enter first name "Sarah" and last name "James"
    And I enter email "sarah.johnson@edgecom.com"
    And I enter phone "555-1234"
    And I select account "Edge Communications"
    And I click Save on New Contact page
    Then I should see contact "Sarah James" is created successfully
    
    # Opportunity Creation
    When I navigate to Opportunities tab
    And I click New button on Opportunities page
    And I enter opportunity name "Edge Communications - Q1 Renewal"
    And I select account "Edge Communications"
    And I enter close date as 30 days from today
    And I select stage as "Proposal/Price Quote"
    And I enter amount "50000"
    And I select type as "Existing Business"
    And I enter probability "75"
    And I click Save on New Opportunity page
    Then I should see opportunity "Edge Communications - Q1 Renewal" is created successfully
    
    # Cleanup - Delete Opportunity
    When I delete the created opportunity
    Then the opportunity should be deleted successfully
    
    # Cleanup - Delete Contact
    When I navigate to the created contact
    And I delete the created contact
    Then the contact should be deleted successfully
