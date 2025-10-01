from pytest_bdd import scenarios, given, when, then


scenarios('../features/login.feature')

@given("the user is on the login page")
def go_to_login(get_page):
    pass

@when('the user enters username "standard_user"')
def enter_username(login_page):
    login_page.enter_username("standard_user")

@when('the user enters password "secret_sauce"')
def enter_password(login_page):
    login_page.enter_password("secret_sauce")

@when("the user clicks the login button")
def click_login(login_page):
    login_page.click_login_button()

@then("the user should see the inventory list")
def check_inventory_list(login_page):
    assert login_page.is_inventory_list_displayed()

@then("the products should be displayed")
def check_products(login_page):
    assert login_page.are_products_displayed() > 0
    