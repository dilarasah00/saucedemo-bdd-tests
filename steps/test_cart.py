from pytest_bdd import scenarios, given, when, then

scenarios('../features/cart.feature')

@given('the user is logged in with username "standard_user" and password "secret_sauce"')
def login_user(login_page):
    login_page.enter_username("standard_user")
    login_page.enter_password("secret_sauce")
    login_page.click_login_button()

@when('the user adds the first product to the cart')
def add_first_product_to_cart(cart_page):
    product_name = cart_page.get_first_product_name()
    cart_page.first_product_name = product_name
    cart_page.add_first_product_to_cart()
    cart_page.open_cart()

@then('the cart badge should be visible')
def check_cart_badge(cart_page):
    assert cart_page.is_cart_badge_visible()

@then('the cart should contain the product')
def check_cart_product(cart_page):
    assert cart_page.is_cart_item_displayed()
    assert cart_page.is_product_in_cart(cart_page.first_product_name)
