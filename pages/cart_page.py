from pages.base_page import BasePage
import locators
from selenium.webdriver.common.by import By

class CartPage(BasePage):


    def get_first_product_name(self):
        return self.wait_for_element_visible((By.ID,locators.inventory_item_name_locator)).text

    def add_first_product_to_cart(self):
        self.click_to_web_element((By.ID,locators.add_to_cart_backpack_locator))

    def open_cart(self):
        self.click_to_web_element((By.CLASS_NAME,locators.shopping_cart_link_locator))

    def is_cart_badge_visible(self):
        return len(self.wait_for_elements_visible((By.CLASS_NAME,locators.shopping_cart_badge_locator))) > 0

    def is_product_in_cart(self, product_name):
        item = self.wait_for_element_visible((By.CLASS_NAME,locators.inventory_item_name_locator_in_cart)).text
        return item == product_name

    def is_cart_item_displayed(self):
        return self.wait_for_element_visible((By.CSS_SELECTOR,locators.cart_item_locator)).is_displayed()