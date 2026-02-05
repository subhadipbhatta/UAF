Feature: Salesforce Opportunity Management
  As a Salesforce user
  I want to create and manage opportunities
  So that I can track sales prospects

  Scenario: Create and delete an opportunity
    Given I am logged into Salesforce with username "amit_mittal-qpmg@force.com" and password "epam@1234"
    When I navigate to Opportunities tab
    And I click New button
    And I enter opportunity name "Edge Communications - Q3 Renewal"
    And I select account "Edge Communications"
    And I enter close date "07/03/2026"
    And I select stage "Proposal/Price Quote"
    And I enter amount "50000"
    And I select type "Existing Business"
    And I enter probability "75"
    And I click Save
    Then I should see opportunity "Edge Communications - Q3 Renewal" created
    And I should see account name "Edge Communications"
    And I should see close date "07/03/2026"
    And I should see stage "Proposal/Price Quote"
    And I should see amount "₹50,000.00"
    And I should see probability "75%"
    And I should see type "Existing Business"
    When I delete the opportunity
    Then the opportunity should be deleted successfully
