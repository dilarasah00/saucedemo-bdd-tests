import pytest
import chromedriver_autoinstaller
from selenium import webdriver
from pages.login_page import LoginPage
from pages.cart_page import CartPage
from pages.purchase_page import PurchasePage


@pytest.fixture(scope="function")
def driver():
    chromedriver_autoinstaller.install()
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def get_page(driver):
    def _get(page_class):
        return page_class(driver)
    return _get

@pytest.fixture
def login_page(get_page):
    return get_page(LoginPage)

@pytest.fixture
def cart_page(get_page):
    return get_page(CartPage)

@pytest.fixture
def purchase_page(get_page):
    return get_page(PurchasePage)
