from datetime import datetime
import allure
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
    
    attach = driver.get_screenshot_as_png()
    allure.attach(attach, f'Screenshot {datetime.today().strftime('%d.%m.%Y %H:%M:%S')}', allure.attachment_type.PNG)
    driver.quit()