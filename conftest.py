import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from config.config import Config

@pytest.fixture(scope="function")
def driver():
    config = Config()
    
    if config.BROWSER.lower() == "chrome":
        chrome_options = Options()
        if config.HEADLESS:
            chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")
        
        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=chrome_options
        )
    else:
        raise ValueError(f"Unsupported browser: {config.BROWSER}")
    
    driver.implicitly_wait(config.IMPLICIT_WAIT)
    
    yield driver
    
    driver.quit()