Feature: SauceDemo Invalid Login
  As a user
  I want to log in to SauceDemo
  So that I can see an error message if login fails

  Scenario Outline: Login fails with invalid credentials
    Given the user is on the login page
    When the user enters username "<username>"
    And the user enters password "<password>"
    And the user clicks the login button
    Then the user should see the error message "<error_message>"

  Examples:
    | username        | password      | error_message                    |
    | wrong_user      | secret_sauce  | Epic sadface: Username and password do not match any user in this service |
    | standard_user   | wrong_pass    | Epic sadface: Username and password do not match any user in this service |
    | standard_user   | <empty>       | Epic sadface: Password is required |
    | <empty>         |secret_sauce   | Epic sadface: Username is required |
