Feature: Navigate and Validate Accounts

Scenario: Locate an account and confirm details
  Given browse to the app Custom_Sales
  And I am already in Salesforce
  And the main page is fully loaded
  When I go to the Cases area
  And I open the list for Cases
  And the plural object name is "Cases"
  And I choose the list view "All Open Cases"
  And I take a full page screenshot
  And I pick the case number "00001024"
  Then I should be on the record for object "Case"
  And the field "Status" for object "Case" should equal "New"
  And I take a full page screenshot
