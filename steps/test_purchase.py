from pytest_bdd import scenarios, given, when, then

scenarios('../features/purchase.feature')


@given('the user is logged in with username "standard_user" and password "secret_sauce"')
def login_user(login_page):
    login_page.enter_username("standard_user")
    login_page.enter_password("secret_sauce")
    login_page.click_login_button()


@when('the user adds a product to the cart')
def add_product_to_cart(cart_page):
    cart_page.add_first_product_to_cart()
    cart_page.open_cart()


@when('proceeds to checkout')
def proceed_to_checkout(purchase_page):
    purchase_page.click_checkout_button()


@when('enters shipping information with first name "John", last name "Doe" and zip code "12345"')
def enter_shipping_information(purchase_page):
    purchase_page.enter_firstname("John")
    purchase_page.enter_lastname("Doe")
    purchase_page.enter_postalcode("12345")
    purchase_page.click_continue_button()


@then('the checkout overview should display "Payment Information:"')
def payment_information_displayed(purchase_page):
    assert purchase_page.check_payment_info() == "Payment Information:"


@then('the checkout overview should display "Shipping Information:"')
def shipping_information_displayed(purchase_page):
    assert purchase_page.check_shipping_info() == "Shipping Information:"


@then('the checkout overview should display "Price Total"')
def price_total_displayed(purchase_page):
    assert purchase_page.check_price_info() == "Price Total"


@when('the user finishes the purchase')
def finish_purchase(purchase_page):
    purchase_page.click_finish_button()


@then('the order confirmation message should be displayed')
def order_confirmation_displayed(purchase_page):
    assert purchase_page.check_order_confirmation_message() == "Thank you for your order!"
