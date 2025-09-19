import pytest
from pages.login_page import LoginPage
from config.config import Config

class TestProducts:
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.driver = driver
        self.login_page = LoginPage(driver)
        self.config = Config()
        self.products_page = self.login_page.navigate_to_login().login(
            self.config.SAUCE_USERNAME, 
            self.config.SAUCE_PASSWORD
        )
    
    def test_product_sorting_name_az(self):
        self.products_page.sort_products("Name (A to Z)")
        product_names = self.products_page.get_product_names()
        assert product_names == sorted(product_names)
    
    def test_product_sorting_name_za(self):
        self.products_page.sort_products("Name (Z to A)")
        product_names = self.products_page.get_product_names()
        assert product_names == sorted(product_names, reverse=True)
    
    def test_product_sorting_price_low_high(self):
        self.products_page.sort_products("Price (low to high)")
        product_prices = self.products_page.get_product_prices()
        assert product_prices == sorted(product_prices)
    
    def test_product_sorting_price_high_low(self):
        self.products_page.sort_products("Price (high to low)")
        product_prices = self.products_page.get_product_prices()
        assert product_prices == sorted(product_prices, reverse=True)
    
    def test_add_product_to_cart(self):
        initial_count = self.products_page.get_cart_count()
        self.products_page.add_product_to_cart()
        new_count = self.products_page.get_cart_count()
        assert new_count == initial_count + 1