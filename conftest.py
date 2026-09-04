import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

pytest_plugins = [
    'fixtures.pages',
    'fixtures.data',
    'fixtures.files',
]

@pytest.fixture(scope='function')
def driver():
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--window-size=1920,1080')
    options.add_argument('--disable-blink-features=AutomationControlled')
    
    driver = webdriver.Chrome(options=options)

    yield driver
    
    driver.quit()