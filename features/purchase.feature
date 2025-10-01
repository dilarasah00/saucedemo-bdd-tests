Feature: User completes purchase

    Scenario Outline: User completes purchase and verifies checkout overview
        Given the user is logged in with username "standard_user" and password "secret_sauce"
        When the user adds a product to the cart
        And proceeds to checkout
        And enters shipping information with first name "John", last name "Doe" and zip code "12345"
        Then the checkout overview should display "Payment Information:"
        And the checkout overview should display "Shipping Information:"
        And the checkout overview should display "Price Total"
        When the user finishes the purchase
        Then the order confirmation message should be displayed
