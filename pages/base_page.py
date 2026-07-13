from config import TIMEOUT, BASE_URL
from selenium.webdriver.support.ui import WebDriverWait as wait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.select import Select
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.common.exceptions import InvalidSwitchToTargetException

class BasePage:

    BASE_URL = BASE_URL

    def __init__(self, driver:WebDriver):
        self.driver = driver
        self.action = ActionChains(driver)

    def open(self, url:str) -> None:
        self.driver.get(self.BASE_URL + url)

    def go_back(self):
        self.driver.back()

    @property
    def url(self):
        return self.driver.current_url
    
    def element_is_visible(self, locator:tuple, timeout:int=TIMEOUT) -> WebElement:
        self.scroll_to_element(locator)
        return wait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
    
    def elements_are_visible(self, locator:tuple, timeout:int=TIMEOUT) -> WebElement:
        return wait(self.driver, timeout).until(
            EC.visibility_of_all_elements_located(locator)
        )
    
    def element_is_clickable(self, element: WebElement|tuple, timeout:int=TIMEOUT) -> WebElement:                
        self.scroll_to_element(element)
        return wait(self.driver, timeout).until(
            EC.element_to_be_clickable(element)
        )
    
    def element_is_present(self, locator:tuple, timeout:int=TIMEOUT) -> WebElement:
        return wait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
    
    def elements_are_present(self, locator:tuple, timeout:int=TIMEOUT) -> list[WebElement]:
        return wait(self.driver, timeout).until(
            EC.presence_of_all_elements_located(locator)
        )
    
    def element_is_not_visible(self, locator:tuple, timeout:int=TIMEOUT) -> WebElement:
        return wait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )
    
    def element_is_selected(self, locator:tuple, timeout:int=TIMEOUT) -> WebElement:
        return wait(self.driver, timeout).until(
            EC.element_located_to_be_selected(locator)
        )
    
    def element_is_not_selected(self, locator:tuple, timeout:int=TIMEOUT) -> WebElement:
        return wait(self.driver, timeout).until_not(
            EC.element_located_to_be_selected(locator)
        )
    
    def scroll_to_element(self, element: WebElement|tuple) -> None:   
        if type(element) == tuple:
            element = self.element_is_present(element)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    
    def dropdown(self, dropdown_locator:tuple) -> Select:
        """
        Args:
            dropdown_locator (tuple): Selenium locator for select WebElement
        Returns:
            Select object
        """
        select = self.element_is_clickable(dropdown_locator)
        return Select(select)
    
    def click_and_switch_to_new_tab(self, element: WebElement|tuple, timeout:int=TIMEOUT) -> str:
        tabs_before_click = self.driver.window_handles
        self.element_is_clickable(element).click()

        wait(self.driver, timeout).until(EC.new_window_is_opened(tabs_before_click))
        tabs_after_click = self.driver.window_handles
        difference = set(tabs_after_click)-set(tabs_before_click)

        if len(difference)>1:
            raise InvalidSwitchToTargetException('There were more than 1 new tabs opened')

        new_tab = list(difference)[0]
        self.driver.switch_to.window(new_tab)

        return new_tab
