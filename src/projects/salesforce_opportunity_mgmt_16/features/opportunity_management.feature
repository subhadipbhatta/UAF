@opportunity_management
Feature: Salesforce Opportunity Management
  As a Salesforce user
  I want to create, verify, and delete opportunities
  So that I can manage the sales pipeline effectively

  Background:
    Given I am logged into Salesforce

  @create_opportunity @smoke
  Scenario: Create a new opportunity and verify its details
    Given I navigate to the Opportunities page
    When I click on the New button to create an opportunity
    And I fill in the opportunity details:
      | Field            | Value                            |
      | Opportunity Name | Edge Communications - Q3 Renewal |
      | Account Name     | Edge Communications              |
      | Close Date       | 30 days from today               |
      | Stage            | Proposal/Price Quote             |
      | Amount           | 50000                            |
      | Type             | Existing Business                |
      | Probability      | 75                               |
    And I save the opportunity
    Then I should see the opportunity detail page
    And the opportunity name should be "Edge Communications - Q3 Renewal"
    And the account name should be "Edge Communications"
    And the stage should be "Proposal/Price Quote"

  @delete_opportunity @smoke
  Scenario: Delete an existing opportunity
    Given I navigate to the Opportunities page
    And I open the opportunity "Edge Communications - Q3 Renewal"
    When I delete the opportunity
    Then I should see a success message confirming deletion
    And the opportunity should no longer appear in the list
