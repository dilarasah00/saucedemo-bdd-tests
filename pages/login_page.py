from pages.base_page import BasePage
import locators
from selenium.webdriver.common.by import By

class LoginPage(BasePage):

    def enter_username(self,username):
        self.input_text((By.ID, locators.username_input_locator),username)

    def enter_password(self,password):
        self.input_text((By.ID,locators.password_input_locator),password)

    def click_login_button(self):
        self.click_to_web_element((By.ID,locators.login_button_locator))

    def is_inventory_list_displayed(self):
        inventory_list = self.wait_for_element_visible((By.CSS_SELECTOR,locators.inventory_list_locator))
        return inventory_list.is_displayed()
    
    def are_products_displayed(self):
        products = self.wait_for_elements_visible((By.CLASS_NAME,locators.inventory_item_locator))
        return len(products)
    
    def error_message(self):
        return self.get_status_message((By.CSS_SELECTOR,locators.error_message_locator))