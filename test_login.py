import pytest
from pages.login_page import LoginPage
from config.config import Config

class TestLogin:
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.driver = driver
        self.login_page = LoginPage(driver)
        self.config = Config()
    
    def test_successful_login(self):
        products_page = self.login_page.navigate_to_login().login(
            self.config.SAUCE_USERNAME, 
            self.config.SAUCE_PASSWORD
        )
        assert "inventory" in self.driver.current_url
        assert products_page.is_products_page_displayed()
    
    def test_failed_login_invalid_username(self):
        self.login_page.navigate_to_login().enter_username("invalid_user").enter_password(
            self.config.SAUCE_PASSWORD
        ).click_login()
        error_message = self.login_page.get_error_message()
        assert error_message is not None
        assert "Username and password do not match" in error_message
    
    def test_failed_login_invalid_password(self):
        self.login_page.navigate_to_login().enter_username(
            self.config.SAUCE_USERNAME
        ).enter_password("invalid_password").click_login()
        error_message = self.login_page.get_error_message()
        assert error_message is not None
        assert "Username and password do not match" in error_message
    
    def test_failed_login_locked_user(self):
        self.login_page.navigate_to_login().enter_username("locked_out_user").enter_password(
            self.config.SAUCE_PASSWORD
        ).click_login()
        error_message = self.login_page.get_error_message()
        assert error_message is not None
        assert "Sorry, this user has been locked out" in error_message