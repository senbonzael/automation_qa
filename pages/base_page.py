from selenium.webdriver.support.ui import WebDriverWait as wait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from config import TIMEOUT, BASE_URL
from selenium.webdriver.support.select import Select

class BasePage:

    BASE_URL = BASE_URL

    def __init__(self, driver):
        self.driver = driver
        self.action = ActionChains(driver)

    def open(self, url):
        self.driver.get(self.BASE_URL + url)
    
    def element_is_visible(self, locator, timeout=TIMEOUT):
        self.scroll_to_element_located(locator)
        return wait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
    
    def elements_are_visible(self, locator, timeout=TIMEOUT):
        return wait(self.driver, timeout).until(
            EC.visibility_of_all_elements_located(locator)
        )
    
    def element_is_clickable(self, locator, timeout=TIMEOUT):
        self.scroll_to_element_located(locator)
        return wait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
    
    def element_is_present(self, locator, timeout=TIMEOUT):
        return wait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
    
    def elements_are_present(self, locator, timeout=TIMEOUT):
        return wait(self.driver, timeout).until(
            EC.presence_of_all_elements_located(locator)
        )
    
    def element_is_not_visible(self, locator, timeout=TIMEOUT):
        return wait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )
    
    def element_is_selected(self, locator, timeout=TIMEOUT):
        return wait(self.driver, timeout).until(
            EC.element_located_to_be_selected(locator)
        )
    
    def element_is_not_selected(self, locator, timeout=TIMEOUT):
        return wait(self.driver, timeout).until_not(
            EC.element_located_to_be_selected(locator)
        )
    
    def scroll_to_element_located(self, locator):
        element = self.element_is_present(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    
    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    
    def dropdown(self, dropdown_locator):
        """
        Args:
            dropdown_locator (tuple): Selenium locator for select WebElement
        Returns:
            Select object
        """
        select = self.element_is_clickable(dropdown_locator)
        return Select(select)