from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    # Locators
    FIRST_NAME_FIELD = (By.ID, 'first-name')
    LAST_NAME_FIELD = (By.ID, 'last-name')
    POSTAL_CODE_FIELD = (By.ID, 'postal-code')
    CONTINUE_BUTTON = (By.ID, 'continue')
    FINISH_BUTTON = (By.ID, 'finish')
    CANCEL_BUTTON = (By.ID, 'cancel')
    COMPLETE_HEADER = (By.CLASS_NAME, 'complete-header')
    
    def enter_shipping_info(self, first_name, last_name, postal_code):
        self.wait.until(EC.visibility_of_element_located(self.FIRST_NAME_FIELD)).send_keys(first_name)
        self.wait.until(EC.visibility_of_element_located(self.LAST_NAME_FIELD)).send_keys(last_name)
        self.wait.until(EC.visibility_of_element_located(self.POSTAL_CODE_FIELD)).send_keys(postal_code)
        return self
    
    def continue_to_overview(self):
        self.wait.until(EC.element_to_be_clickable(self.CONTINUE_BUTTON)).click()
        return self
    
    def finish_checkout(self):
        self.wait.until(EC.element_to_be_clickable(self.FINISH_BUTTON)).click()
        return self
    
    def is_order_complete(self):
        try:
            return "Thank you for your order" in self.wait.until(EC.visibility_of_element_located(self.COMPLETE_HEADER)).text
        except:
            return False
    
    def cancel_checkout(self):
        self.wait.until(EC.element_to_be_clickable(self.CANCEL_BUTTON)).click()
        from pages.cart_page import CartPage
        return CartPage(self.driver)