Feature: Open Accounts

Scenario: Open account a
  Given I am on Salesforce
  When I click Accounts tab
  And I select All Accounts
  And I click account "a"
  Then I should see account name field equals "a"
