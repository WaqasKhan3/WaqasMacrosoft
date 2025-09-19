from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

class ProductsPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    # Locators
    PRODUCTS_TITLE = (By.CLASS_NAME, 'title')
    SORT_DROPDOWN = (By.CLASS_NAME, 'product_sort_container')
    PRODUCT_NAMES = (By.CLASS_NAME, 'inventory_item_name')
    PRODUCT_PRICES = (By.CLASS_NAME, 'inventory_item_price')
    ADD_TO_CART_BUTTON = (By.XPATH, "//button[contains(text(), 'Add to cart')]")
    CART_BADGE = (By.CLASS_NAME, 'shopping_cart_badge')
    CART_LINK = (By.CLASS_NAME, 'shopping_cart_link')
    MENU_BUTTON = (By.ID, 'react-burger-menu-btn')
    LOGOUT_LINK = (By.ID, 'logout_sidebar_link')
    
    def is_products_page_displayed(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.PRODUCTS_TITLE)).is_displayed()
        except:
            return False
    
    def sort_products(self, sort_by):
        dropdown = Select(self.wait.until(EC.element_to_be_clickable(self.SORT_DROPDOWN)))
        dropdown.select_by_visible_text(sort_by)
        return self
    
    def get_product_names(self):
        return [element.text for element in self.wait.until(EC.visibility_of_all_elements_located(self.PRODUDUCT_NAMES))]
    
    def get_product_prices(self):
        return [float(element.text.replace('$', '')) for element in self.wait.until(EC.visibility_of_all_elements_located(self.PRODUCT_PRICES))]
    
    def add_product_to_cart(self, index=0):
        buttons = self.wait.until(EC.visibility_of_all_elements_located(self.ADD_TO_CART_BUTTON))
        buttons[index].click()
        return self
    
    def get_cart_count(self):
        try:
            return int(self.wait.until(EC.visibility_of_element_located(self.CART_BADGE)).text)
        except:
            return 0
    
    def go_to_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()
        from pages.cart_page import CartPage
        return CartPage(self.driver)
    
    def logout(self):
        self.wait.until(EC.element_to_be_clickable(self.MENU_BUTTON)).click()
        self.wait.until(EC.element_to_be_clickable(self.LOGOUT_LINK)).click()
        from pages.login_page import LoginPage
        return LoginPage(self.driver)