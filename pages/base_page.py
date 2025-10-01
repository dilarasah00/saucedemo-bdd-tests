from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,20)


    def wait_for_element_visible(self,locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    def wait_for_elements_visible(self,locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))
    
    
    def click_to_web_element(self, locator):  
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def input_text(self,locator,text):
        self.wait.until(EC.visibility_of_element_located(locator)).send_keys(text) 
    
    def input_text_and_submit(self,locator,text):
        self.wait.until(EC.visibility_of_element_located(locator)).send_keys(text + Keys.ENTER)

    
    def get_status_message(self,locator): 
        message = self.wait.until(EC.visibility_of_element_located(locator)).text
        return message
    
    def get_current_url(self):
        return self.driver.current_url
    
    def scroll_to_element(self,locator):
        element = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(locator)
                )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        element.click()

