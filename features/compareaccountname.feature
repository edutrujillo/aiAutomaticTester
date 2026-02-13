Feature: Navigate and Validate Accounts

Scenario: Locate an account and confirm details
  Given Given browse to the app Custom_Sales
  And I am already in Salesforce
  And the main page is fully loaded
  When I click to the Accounts main tab
  And I open the list for Accounts
  And I take a full page screenshot
  And the plural object name is "Accounts"
  And I choose the list view "All Accounts"
  And I take a full page screenshot
  And I pick the account named "a"
  Then I should be on the record for object "Account"
  And I should open the sub tab "Details" with active value "detailTab"
  And the field "Name" for object "Account" should equal "a"
  And I take a full page screenshot
