from datetime import datetime
import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import WebDriverException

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
    try:
        yield driver
    finally:
        driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    result = outcome.get_result()

    if result.when == 'call' and result.failed:
        driver = item.funcargs.get('driver')

        if driver:
            try:
                attach = driver.get_screenshot_as_png()
                allure.attach(attach, f'Screenshot {datetime.today().strftime("%d.%m.%Y %H:%M:%S")}', allure.attachment_type.PNG)
            except Exception as e:
                allure.attach(str(e), 'Screenshot failed', allure.attachment_type.TEXT)