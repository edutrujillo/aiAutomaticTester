Feature: View accounts list in Salesforce

  As a Salesforce user
  I want to search for one account using all accounts listview
  So that I can verify a specific account exists

  Scenario: Verify account "a" exists in All Accounts list
    Given I am on the Salesforce Home page and I don't need to navigate to other screen
    When I click on 'Accounts' tab
    And I click on 'All Accounts' List View
    And I click on the account named 'a'
    And I click on the 'Details' tab
    Then I should see 'Account Name' equals 'a'
