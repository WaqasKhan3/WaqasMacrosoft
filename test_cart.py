import pytest
from pages.login_page import LoginPage
from config.config import Config

class TestCart:
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.driver = driver
        self.login_page = LoginPage(driver)
        self.config = Config()
        self.products_page = self.login_page.navigate_to_login().login(
            self.config.SAUCE_USERNAME, 
            self.config.SAUCE_PASSWORD
        )
        self.products_page.add_product_to_cart()
        self.cart_page = self.products_page.go_to_cart()
    
    def test_cart_item_count(self):
        assert self.cart_page.get_cart_items_count() == 1
    
    def test_proceed_to_checkout(self):
        checkout_page = self.cart_page.proceed_to_checkout()
        assert "checkout" in self.driver.current_url
    
    def test_continue_shopping(self):
        products_page = self.cart_page.continue_shopping()
        assert "inventory" in self.driver.current_url