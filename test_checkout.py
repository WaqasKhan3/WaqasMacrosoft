import pytest
from pages.login_page import LoginPage
from config.config import Config

class TestCheckout:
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
        self.checkout_page = self.cart_page.proceed_to_checkout()
    
    def test_complete_checkout(self):
        self.checkout_page.enter_shipping_info("John", "Doe", "12345")
        self.checkout_page.continue_to_overview()
        self.checkout_page.finish_checkout()
        assert self.checkout_page.is_order_complete()
    
    def test_cancel_checkout(self):
        cart_page = self.checkout_page.cancel_checkout()
        assert "cart" in self.driver.current_url