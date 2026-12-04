from selenium.webdriver import Keys
from config import TIMEOUT, BASE_URL
from selenium.webdriver.support.ui import WebDriverWait as wait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.select import Select
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.common.exceptions import NoSuchShadowRootException, StaleElementReferenceException, InvalidSwitchToTargetException, NoSuchElementException, TimeoutException

class BasePage:

    BASE_URL = BASE_URL

    def __init__(self, driver:WebDriver):
        self.driver = driver
        self.action = ActionChains(driver)

    def open(self, url:str) -> None:
        self.driver.get(self.BASE_URL + url)

    def go_back(self):
        self.driver.back()

    def refresh(self):
        self.driver.refresh()

    @property
    def url(self):
        return self.driver.current_url

    @staticmethod
    def element_str(element:WebElement|tuple):
        # метод для читаемого представления элемента в сообщениях об ошибке в методах ожидания элементов
        if isinstance(element, WebElement):
            role = element.aria_role
            acc_name = element.accessible_name
            tag = element.tag_name
            if role and acc_name:
                result = f'WebElement: <{tag} role="{role}" name="{acc_name}">'
            elif acc_name:
                result = f'WebElement: <{tag} name="{acc_name}">'
            else:
                result = f'WebElement: <{tag} class={element.get_attribute("class")}'
        else:
            result = str(element)
        return result 

    def element_is_visible(self, locator:tuple, timeout:int=TIMEOUT, error_message:str='') -> WebElement:
        return wait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator),
            error_message if error_message else f'Timed out after {timeout}s waiting for element {str(locator)} to be visible'
        )
    
    def elements_are_visible(self, locator:tuple, timeout:int=TIMEOUT, error_message:str='') -> list[WebElement]:
        return wait(self.driver, timeout).until(
            EC.visibility_of_all_elements_located(locator),
            error_message if error_message else f'Timed out after {timeout}s waiting for elements {str(locator)} to be visible'
        )
    
    def element_is_clickable(self, element: WebElement|tuple, timeout:int=TIMEOUT, error_message:str=None) -> WebElement:                
        return wait(self.driver, timeout).until(
            EC.element_to_be_clickable(element),
            error_message if error_message else f'Timed out after {timeout}s waiting for element {self.element_str(element)} to be clickable'
        )
    
    def element_is_present(self, locator:tuple, timeout:int=TIMEOUT, error_message:str='') -> WebElement:
        return wait(self.driver, timeout).until(
            EC.presence_of_element_located(locator),
            error_message if error_message else f'Timed out after {timeout}s waiting for element {str(locator)} to be present'
        )
    
    def elements_are_present(self, locator:tuple, timeout:int=TIMEOUT, error_message:str='') -> list[WebElement]:
        return wait(self.driver, timeout).until(
            EC.presence_of_all_elements_located(locator),
            error_message if error_message else f'Timed out after {timeout}s waiting for elements {str(locator)} to be present'
        )

    def element_is_not_present(self, locator:tuple, timeout:int=TIMEOUT, error_message:str='') -> bool:
        return wait(self.driver, timeout).until_not(
            EC.presence_of_element_located(locator),
            error_message if error_message else f'Element {str(locator)} is still present after {timeout}s'
        )
    
    def element_is_not_visible(self, locator:tuple, timeout:int=TIMEOUT, error_message:str=''):
        return wait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator),
            error_message if error_message else f'Element {str(locator)} is still visible after {timeout}s'
        )
    
    def element_is_selected(self, locator:tuple, timeout:int=TIMEOUT, error_message:str='') -> WebElement:
        return wait(self.driver, timeout).until(
            EC.element_located_to_be_selected(locator),
            error_message if error_message else f'Timed out after {timeout}s waiting for element {str(locator)} to be selected'
        )
    
    def element_is_not_selected(self, locator:tuple, timeout:int=TIMEOUT, error_message:str=''):
        return wait(self.driver, timeout).until_not(
            EC.element_located_to_be_selected(locator),
            error_message if error_message else f'Element {str(locator)} is still selected after {timeout}s'
        )
    
    def element_contains_text(self, target_text:str, locator:tuple, timeout:int=TIMEOUT, error_message:str=''):
        return wait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(locator, target_text),
            error_message if error_message else f'Timed out after {timeout}s waiting for element {str(locator)} to content text "{target_text}"'
        )

    def element_has_attribute(self, target_attribute:str, locator:tuple, timeout:int=TIMEOUT, error_message:str=''):
        return wait(self.driver, timeout).until(
            EC.element_attribute_to_include(locator, target_attribute),
            error_message if error_message else f'Timed out after {timeout}s waiting for element {str(locator)} to have "{target_attribute}" attribute'
        )
    
    def wait_for_element_attribute_value(self, target_attribute:str, target_value, locator:tuple, timeout:int=TIMEOUT, error_message:str=''):
        return wait(self.driver, timeout).until(
            EC.text_to_be_present_in_element_attribute(locator, target_attribute, target_value),
            error_message if error_message else f'Timed out after {timeout}s waiting for element {str(locator)} attribute "{target_attribute}" to be "{target_value}"'
        )
    
    def wait_for_element_css_property_to_change(self, target_property:str, initial_value, locator:tuple, timeout:int=TIMEOUT, error_message:str=''):
        return wait(self.driver, timeout).until(
            lambda _: self.element_is_present(locator, 1).value_of_css_property(target_property) != initial_value, 
            error_message if error_message else f'Timed out after {timeout}s waiting for element {str(locator)} css property "{target_property}" to change')
        
    def wait_for_element_text(self, locator:tuple, timeout:int=TIMEOUT, error_message:str=''):
        element = self.element_is_visible(locator)
        initial_text = element.text
        try:
            wait(self.driver, timeout).until(
                EC.none_of(EC.text_to_be_present_in_element(locator, initial_text)))
            return element.text
        except:
            return initial_text

    def scroll_to_element(self, element: WebElement|tuple) -> None:   
        if isinstance(element, tuple):
            element = self.element_is_present(element)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        return element
    
    def dropdown(self, select:tuple|WebElement) -> Select:
        if isinstance(select, tuple):
            select = self.element_is_clickable(select)
        return Select(select)
    
    @property
    def opened_tabs(self):
        return self.driver.window_handles

    @property
    def current_tab(self):
        return self.driver.current_window_handle
    
    def tab_close(self):
        self.driver.close()

    def click_and_switch_to_new_tab(self, element: WebElement|tuple, timeout:int=TIMEOUT) -> str:
        tabs_before_click = self.opened_tabs
        self.element_is_clickable(element).click()

        wait(self.driver, timeout).until(EC.new_window_is_opened(tabs_before_click))
        tabs_after_click = self.opened_tabs
        difference = set(tabs_after_click)-set(tabs_before_click)
        if len(difference)>1:
            raise InvalidSwitchToTargetException('There were more than 1 new tabs opened')

        new_tab = list(difference)[0]
        self.driver.switch_to.window(new_tab)

        return new_tab

    def wait_for_page_load(self, timeout:int=TIMEOUT):
        wait(self.driver, timeout).until(
            lambda driver: driver.execute_script('return document.readyState') == 'complete'
        )

    def switch_to_iframe(self, frame: WebElement|tuple):
        frame_element = self.scroll_to_element(frame)
        self.driver.switch_to.frame(frame_element)

    def exit_iframe(self):
        self.driver.switch_to.default_content()
    
    def press_tab(self):
        self.action.send_keys(Keys.TAB).perform()

    def click_outside_element(self, element: WebElement|tuple):
        if isinstance(element, tuple):
            element = self.element_is_visible(element)
        x_offset = element.size['width']/2+10
        self.action.move_to_element_with_offset(element, x_offset, 0).click().perform()
    
    def get_shadow_element(self, shadow_host_locator, element_locator, timeout:int=TIMEOUT):
        def check_element(_):
            try:
                shadow_root = self.driver.find_element(*shadow_host_locator).shadow_root
                element = shadow_root.find_element(*element_locator)
                return element
            except (NoSuchElementException, StaleElementReferenceException, NoSuchShadowRootException):
                return False
        return wait(self.driver, timeout).until(check_element)
    
    def get_clickable_shadow_element(self, shadow_host_locator, element_locator, timeout:int=TIMEOUT):
        def check_element(_):
            try:
                shadow_root = self.driver.find_element(*shadow_host_locator).shadow_root
                element = shadow_root.find_element(*element_locator)
                return element if element.is_displayed() and element.is_enabled() else False 
            except (NoSuchElementException, StaleElementReferenceException, NoSuchShadowRootException):
                return False
        return wait(self.driver, timeout).until(check_element)
    
    def get_clickable_nested_shadow_element(self, outer_host_locator, inner_host_locator, element_locator, timeout:int=TIMEOUT):
        def check_element(_):
            try:
                outer_shadow_root = self.driver.find_element(*outer_host_locator).shadow_root
                inner_shadow_root = outer_shadow_root.find_element(*inner_host_locator).shadow_root
                element = inner_shadow_root.find_element(*element_locator)
                return element if element.is_displayed() and element.is_enabled() else False
            except (NoSuchElementException, StaleElementReferenceException, NoSuchShadowRootException):
                return False
        return wait(self.driver, timeout).until(check_element)

    def scroll_to_bottom_of_element(self, element:WebElement):
        self.driver.execute_script('arguments[0].scrollTop = arguments[0].scrollHeight', element)
    
    def scroll_element(self, element: WebElement):
        self.driver.execute_script('arguments[0].scrollTop += arguments[0].clientHeight', element)
    
    def wait_for_new_elements(self, locator:tuple, initial_count:int, timeout:int = TIMEOUT):
        wait(self.driver, timeout).until(lambda _: len(self.driver.find_elements(*locator)) > initial_count)
