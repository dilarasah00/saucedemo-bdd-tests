from pages.base_page import BasePage
import locators
from selenium.webdriver.common.by import By

class PurchasePage(BasePage):  

    def click_checkout_button(self):
        self.click_to_web_element((By.ID,locators.checkout_button_locator))

    def enter_firstname(self,firstname):
        self.input_text((By.ID, locators.firstname_input_locator),firstname)
    
    def enter_lastname(self,lastname):
        self.input_text((By.ID, locators.lastname_input_locator),lastname)
    
    def enter_postalcode(self,postal_code):
        self.input_text((By.ID, locators.postalcode_input_locator),postal_code)

    def click_continue_button(self):
        self.click_to_web_element((By.ID,locators.continue_button_locator))
    
    def check_payment_info(self):
        return self.wait_for_element_visible((By.XPATH,locators.payment_info_locator)).text
    
    def check_shipping_info(self):
        return self.wait_for_element_visible((By.CSS_SELECTOR,locators.shipping_info_locator)).text
    
    def check_price_info(self):
        return self.wait_for_element_visible((By.CSS_SELECTOR,locators.price_info_locator)).text
        
    def click_finish_button(self):
        self.click_to_web_element((By.ID,locators.finish_button))

    def check_order_confirmation_message(self):
        return self.get_status_message((By.CLASS_NAME,locators.order_confirmation_message_locator))
