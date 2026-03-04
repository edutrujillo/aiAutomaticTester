Feature: Create and Close Opportunity

Scenario: Create a new opportunity and move it to Closed Won
  Given Navego a la aplicacion Custom_Sales
  And I am already in Salesforce
  And the main page is fully loaded
  When I click to the Opportunities main tab
  And the plural object name is "Opportunities"
  And I take a full page screenshot
  And I create a new opportunity
  And I close won the current opportunity
  And I wait for the modal to close
  And I should open the sub tab "Details" with active value "detailTab"
  And the field "Stage" for object "Opportunity" should equal "Closed Won"
  Then I take a full page screenshot
