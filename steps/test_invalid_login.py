from pytest_bdd import scenarios, given, when, then, parsers


scenarios('../features/invalid_login.feature')


@given("the user is on the login page")
def go_to_login(login_page):
    pass


@when(parsers.parse('the user enters username "{username}"'))
def enter_username(login_page, username):
    if username == "<empty>":
        username = ""
    login_page.enter_username(username)


@when(parsers.parse('the user enters password "{password}"'))
def enter_password(login_page, password):
    if password == "<empty>":
        password = ""
    login_page.enter_password(password)


@when("the user clicks the login button")
def click_login(login_page):
    login_page.click_login_button()


@then(parsers.parse('the user should see the error message "{error_message}"'))
def check_error_message(login_page, error_message):
    actual_message = login_page.error_message()
    assert actual_message == error_message
