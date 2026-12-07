import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from generator.generator import generated_book, generated_person, generated_file_info

@pytest.fixture(scope='function')
def driver():
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--window-size=1920,1080')
    options.add_argument('--disable-blink-features=AutomationControlled')
    
    driver = webdriver.Chrome(options=options)

    yield driver
    
    driver.quit()


@pytest.fixture
def person():
    yield generated_person()


@pytest.fixture
def book():
    yield generated_book()


@pytest.fixture
def test_file_txt():
    path, text = generated_file_info()
    with path.open('w') as file:
        file.write(text)

    yield path

    path.unlink()
    