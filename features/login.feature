Feature: SauceDemo Login
    As a user
    I want to log in to SauceDemo
    So that I can see the products page

    Scenario: Successful Login
    Given the user is on the login page
    When the user enters username "standard_user"
    And the user enters password "secret_sauce"
    And the user clicks the login button
    Then the user should see the inventory list
    And the products should be displayed

    
