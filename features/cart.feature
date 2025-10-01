Feature: SauceDemo Cart Operations
  As a logged-in user
  I want to add a product to my cart
  So that I can verify it in the cart page

  Scenario: Add first product to cart
    Given the user is logged in with username "standard_user" and password "secret_sauce"
    When the user adds the first product to the cart
    Then the cart badge should be visible
    And the cart should contain the product