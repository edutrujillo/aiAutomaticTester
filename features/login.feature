Feature: User Login
  As a registered user
  I want to enter my credentials
  So that I can access my personal profile

  Scenario: Successful login with valid credentials
    Given the user is on the "Login" page
    When the user enters the username
    And the user enters the password
    And clicks the "Login" button
    Then they should be redirected to the "Dashboard" page
    And they should see the welcome message "Hello, Diego!"

  Scenario: Failed login due to incorrect password
    Given the user is on the "Login" page
    When the user enters the username
    And the user enters the password
    And clicks the "Login" button
    Then they should see an error message "Invalid credentials"
    And the user should remain on the "Login" page