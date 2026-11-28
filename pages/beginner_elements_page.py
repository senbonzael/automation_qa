from selenium.common import ElementNotInteractableException, TimeoutException
from pages.base_page import BasePage
from locators.beginner_elements_locators import DropdownPageLocators, InputPageLocators, ModalWindowsPageLocators, RadioPageLocators, ButtonsPageLocators, LinksPageLocators
from selenium.webdriver.support.color import Color
import requests
import allure


class InputPage(BasePage):

    PAGE_URL = '/input-fields'
    locators = InputPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Open the Input Fields page')
    def open(self):
        return super().open(self.PAGE_URL)

    @allure.step('Enter movie name "{movie}"')
    def enter_movie_name(self, movie):
        self.element_is_clickable(self.locators.MOVIE_FIELD).send_keys(movie)

    @property
    def movie_field_value(self):
        return self.element_is_visible(self.locators.MOVIE_FIELD).get_attribute('value')

    @allure.step('Click submit')
    def click_submit(self):
        self.element_is_clickable(self.locators.SUBMIT_BUTTON).click()

    @property
    def movie_result_message(self):
        return self.element_is_visible(self.locators.MOVIE_RESULT).text
    
    @property
    def append_result_message(self):
        return self.element_is_visible(self.locators.APPEND_RESULT).text

    @allure.step('Append text "{text}" to the field')
    def append_text(self, text):
        self.element_is_clickable(self.locators.APPEND_FIELD).send_keys(text)

    @allure.step('Click read')
    def click_read(self):
        self.element_is_clickable(self.locators.READ_VALUE_BUTTON).click()
        
    @property
    def read_field_value(self):
        return self.element_is_visible(self.locators.FIELD_TO_READ).get_attribute('value')
        
    @property
    def read_result_message(self):
        return self.element_is_visible(self.locators.READ_VALUE_RESULT).text

    @property
    def clear_field_value(self):
        return self.element_is_visible(self.locators.FIELD_TO_CLEAR).get_attribute('value')

    @allure.step('Click clear')
    def click_clear(self):
        self.element_is_clickable(self.locators.CLEAR_BUTTON).click()
        
    @property
    def clear_result_message(self):
        return self.element_is_visible(self.locators.CLEAR_RESULT).text

    @property
    def input_is_disabled(self):
        return not self.element_is_visible(self.locators.DISABLED_FIELD).is_enabled()
        
    @property
    def disabled_field_value(self):
        return self.element_is_visible(self.locators.DISABLED_FIELD).get_attribute('value')

    @allure.step('Type into disabled field')
    def type_into_disabled_field(self, text):
        try:
            self.element_is_visible(self.locators.DISABLED_FIELD).send_keys(text)
        except ElementNotInteractableException:
            pass
        
    @property
    def input_is_readonly(self):
        return self.element_has_attribute('readonly', self.locators.READONLY_FIELD)
        
    @property
    def readonly_field_value(self):
        return self.element_is_visible(self.locators.READONLY_FIELD).get_attribute('value')        

    @allure.step('Type into readonly field')
    def type_into_readonly_field(self, text):
        try:
            self.element_is_visible(self.locators.READONLY_FIELD).send_keys(text)
        except ElementNotInteractableException:
            pass


class ButtonsPage(BasePage):

    locators = ButtonsPageLocators()
    PAGE_URL = '/buttons'

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Open the Buttons page')
    def open(self):
        return super().open(self.PAGE_URL)
    
    @allure.step('Click go home')
    def click_go_home(self):
        return self.element_is_clickable(self.locators.HOME_BUTTON).click()

    @property
    def go_home_result_message(self):
        return self.element_is_visible(self.locators.GO_HOME_RESULT).text

    @property
    def home_button_label_text(self):
        return self.element_is_visible(self.locators.HOME_BUTTON).text
    
    @allure.step('Click "Find Location" button')
    def click_find_location(self):
        self.element_is_clickable(self.locators.LOCATION_BUTTON).click()

    @property
    def location_button_x_and_y(self):
        return self.element_is_present(self.locators.LOCATION_BUTTON).location

    @staticmethod
    def _make_result_dict(message):
        result = message.lower().replace('px', '')
        result_dict = dict(map(lambda x: int(x) if x.isdigit() else x, item.split(': ')) for item in (result.split(', ')))
        return result_dict

    @property
    def location_result(self):
        message = self.element_is_visible(self.locators.GET_COORDINATES_RESULT).text
        return self._make_result_dict(message)

    @allure.step('Click "Find my color" button')
    def click_find_my_color(self):
        self.element_is_clickable(self.locators.COLOR_BUTTON).click()

    @property
    def color_result(self):
        return self.element_is_visible(self.locators.COLOR_RESULT).text.replace('Background: ', '')

    @property
    def color_button_rgb(self):
        rgba = self.element_is_present(self.locators.COLOR_BUTTON).value_of_css_property('background-color')
        return Color.from_string(rgba).rgb

    @allure.step('Click the button to get its size')
    def click_know_size(self):
        self.element_is_clickable(self.locators.SIZE_BUTTON).click()

    @property
    def size_button_h_and_w(self):
        button = self.element_is_present(self.locators.SIZE_BUTTON)
        return button.size

    @property
    def size_result(self):
        message = self.element_is_visible(self.locators.SIZE_RESULT).text
        return self._make_result_dict(message)

    @property
    def disabled_button_is_disabled(self):
        return not self.element_is_visible(self.locators.DISABLED_BUTTON).is_enabled()

    @property
    def disabled_result_message(self):
        return self.element_is_visible(self.locators.DISABLED_RESULT).text

    @allure.step('Click and hold button')
    def click_and_hold_button(self, hold_time):
        button = self.element_is_clickable(self.locators.HOLD_BUTTON)
        self.action.move_to_element(button).click_and_hold().pause(hold_time).release().perform()

    @property
    def click_and_hold_result_message(self):
        return self.element_is_visible(self.locators.HOLD_RESULT).text

    @allure.step('Double-click the button')
    def double_click_button(self):
        self.action.double_click(self.element_is_clickable(self.locators.DOUBLE_CLICK_BUTTON)).perform()

    @property
    def double_click_result_message(self):
        return self.element_is_visible(self.locators.DOUBLE_CLICK_RESULT).text

    @allure.step('Right-click the button')
    def right_click_button(self):
        self.action.context_click(self.element_is_clickable(self.locators.RIGHT_CLICK_BUTTON)).perform()

    @property
    def right_click_result_message(self):
        return self.element_is_visible(self.locators.RIGHT_CLICK_RESULT).text

    @property
    def all_result_messages(self):
        messages = {self.go_home_result_message,
                self.element_is_visible(self.locators.GET_COORDINATES_RESULT).text,
                self.element_is_visible(self.locators.COLOR_RESULT).text,
                self.element_is_visible(self.locators.SIZE_RESULT).text,
                self.disabled_result_message,
                self.click_and_hold_result_message,
                self.double_click_result_message,
                self.right_click_result_message}
        return messages

    @allure.step('Hover over the "Find my color" button')
    def hover_on_color_button(self):
        self.action.move_to_element(self.element_is_visible(self.locators.COLOR_BUTTON)).perform()

    def wait_for_button_color_change(self, color_before_hover):
        initial_color = Color.from_string(color_before_hover).rgba
        try:
            return self.wait_for_element_css_property_to_change('background-color', initial_color, self.locators.COLOR_BUTTON)
        except TimeoutException:
            return None  


class DropdownPage(BasePage):

    PAGE_URL = '/dropdowns'
    locators = DropdownPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Open the Dropdowns page')
    def open(self):
        return super().open(self.PAGE_URL)

    @allure.step('Select fruit "{text}"')
    def select_fruit_by_text(self, text):
        self.dropdown(self.locators.FRUIT_DROPDOWN).select_by_visible_text(text)
        
    @property
    def selected_fruit_result(self):
        return self.element_is_visible(self.locators.FRUIT_RESULT).text
        
    @allure.step('Select country with value "{value}"')
    def select_country_by_value(self, value):
        self.dropdown(self.locators.COUNTRY_DROPDOWN).select_by_value(value)
        
    @property
    def selected_country(self):
        return self.dropdown(self.locators.COUNTRY_DROPDOWN).first_selected_option.text
        
    @property
    def all_language_options(self):
        return [option.text for option in self.dropdown(self.locators.LANGUAGE_DROPDOWN).options]
        
    @allure.step('Select language "{text}"')
    def select_language_by_text(self, text):
        self.dropdown(self.locators.LANGUAGE_DROPDOWN).select_by_visible_text(text)
        
    @property
    def selected_language_result(self):
        return self.element_is_visible(self.locators.LANGUAGE_RESULT).text
        
    @allure.step('Select superhero "{text}"')
    def select_superhero_by_text(self, text):
        self.dropdown(self.locators.SUPERHEROES_DROPDOWN).select_by_visible_text(text)
        
    @property
    def selected_superheroes(self):
        return [option.text for option in self.dropdown(self.locators.SUPERHEROES_DROPDOWN).all_selected_options]
        
    @allure.step('Open priority dropdown')
    def open_priority_dropdown(self):
        self.element_is_clickable(self.locators.PRIORITY_BUTTON).click()
        
    @property
    def priority_listbox_is_visible(self):
        try:
            self.element_is_visible(self.locators.PRIORITY_LISTBOX, 5)
            return True
        except TimeoutException:
            return False
        
    @allure.step('Choose priority')
    def choose_priority(self, priority:str):
        self.element_is_clickable(self.locators.priority_option(priority.lower())).click()
        
    @property
    def selected_priority_result(self):
        return self.element_is_visible(self.locators.PRIORITY_RESULT).text
        
    @allure.step('Fill city combobox with text "{text}"')
    def fill_city_combobox(self, text):
        self.element_is_clickable(self.locators.CITY_COMBOBOX).send_keys(text)
        
    @property
    def city_visible_options(self):
        return [option.text for option in self.elements_are_visible(self.locators.VISIBLE_CITY_LIST)]


class RadioPage(BasePage):

    PAGE_URL = '/radio-checkbox'
    locators = RadioPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Open the Radio and Checkbox page')
    def open(self):
        return super().open(self.PAGE_URL)

    @allure.step('Click terms checkbox')
    def click_terms_checkbox(self):
        self.element_is_clickable(self.locators.TERMS_CHECKBOX).click()

    @property
    def terms_are_accepted(self):
        return self.element_is_present(self.locators.TERMS_CHECKBOX).is_selected()

    @allure.step('Select {plan} plan radiobutton')
    def select_plan_radiobutton(self, plan:str):
        self.element_is_clickable(self.locators.plan_radiobutton(plan)).click()

    def plan_radiobutton_is_selected(self, plan:str):
        return self.element_is_present(self.locators.plan_radiobutton(plan)).is_selected()

    @allure.step('Select all skills')
    def select_all_skills(self):
        all_skills = self.elements_are_visible(self.locators.SKILL_CHECKBOXES) 
        for skill in all_skills:
            try:
                if not skill.is_selected():
                    skill.click()
            except ElementNotInteractableException:
                pass

    @property
    def all_skills_are_selected(self):
        return all(map(lambda x: x.is_selected(), self.elements_are_visible(self.locators.SKILL_CHECKBOXES)))

    @property
    def subscribe_checkbox_is_checked(self):
        return self.element_is_present(self.locators.SUBSCRIBE_CHECKBOX).is_selected()

    @property
    def disabled_checkbox_is_disabled(self):
        return not self.element_is_visible(self.locators.DISABLED_CHECKBOX).is_enabled()

    @property
    def disabled_radiobutton_is_disabled(self):
        return not self.element_is_visible(self.locators.DISABLED_RADIOBUTTON).is_enabled()

    def assert_disabled_state(self):
        self.element_is_clickable(self.locators.DISABLED_STATE_BUTTON).click()
        return self.element_is_visible(self.locators.DISABLED_STATE_MESSAGE)
    
    @allure.step('Try to check the disabled checkbox')
    def try_check_disabled_checkbox(self):
        try:
            self.element_is_clickable(self.locators.DISABLED_CHECKBOX)
        except TimeoutException:
            pass

    @allure.step('Try to check the disabled radiobutton')
    def try_check_disabled_radiobutton(self):
        try:
            self.element_is_clickable(self.locators.DISABLED_RADIOBUTTON)
        except TimeoutException:
            pass
   

class LinksPage(BasePage):

    PAGE_URL = '/links'
    locators = LinksPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Open the Links page')
    def open(self):
        return super().open(self.PAGE_URL)

    @allure.step('Click "About us" link')
    def open_about_us_link(self):
        self.element_is_clickable(self.locators.ABOUT_US_LINK).click()

    @property
    def about_us_link_url(self):
        return self.element_is_present(self.locators.ABOUT_US_LINK).get_attribute('href')

    @property
    def about_us_link_target(self):
        return self.element_is_present(self.locators.ABOUT_US_LINK).get_attribute('target')

    @allure.step('Open Selenium course link and switch to opened tab')
    def open_and_switch_to_selenium_course_link(self):
        self.click_and_switch_to_new_tab(self.locators.SELENIUM_COURSE_LINK)

    @property
    def selenium_course_link_url(self):
        return self.element_is_present(self.locators.SELENIUM_COURSE_LINK).get_attribute('href')

    @property
    def selenium_course_link_target(self):
        return self.element_is_present(self.locators.SELENIUM_COURSE_LINK).get_attribute('target')

    @allure.step('Get link status code')
    def get_broken_link_status_code(self):
        link = self.element_is_present(self.locators.BROKEN_LINK).get_attribute('href')
        return requests.get(link).status_code

    @allure.step('Click anchor link')
    def click_anchor_link(self):
        self.element_is_clickable(self.locators.ANCHOR_LINK).click()

    @property
    def anchor_href(self):
        return self.element_is_present(self.locators.ANCHOR_LINK).get_attribute('href')

    @allure.step('Click the button for status code {status_code}')
    def click_status_code_button(self, status_code):
        button = self.element_is_clickable(self.locators.status_code_button(status_code))
        button.click()
        return button.text

    @property
    def status(self):     
        message = self.element_is_visible(self.locators.API_STATUS_CODE).text
        code, text = message.strip(')').replace('Status Code: ', '').split(' (')

        return  {
                'code': code,
                'text': text
                }
    

class ModalWindowsPage(BasePage):
    
    PAGE_URL = '/modals'
    locators = ModalWindowsPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Open the Modal Windows page')
    def open(self):
        return super().open(self.PAGE_URL)

    @allure.step('Open simple modal')
    def open_simple_modal(self):
        self.element_is_clickable(self.locators.OPEN_SIMPLE_MODAL_BUTTON).click()

    @allure.step('Close simple modal')
    def close_simple_modal(self):
        self.element_is_clickable(self.locators.SIMPLE_MODAL_CLOSE_BUTTON).click()

    @property
    def simple_modal_is_visible(self):
        try:
            self.element_is_visible(self.locators.SIMPLE_MODAL, 5)
            return True
        except TimeoutException:
            return False
        
    @property
    def simple_modal_result_message(self):
        return self.element_is_visible(self.locators.SIMPLE_MODAL_RESULT_MESSAGE).text

    @allure.step('Open hard course details')
    def open_hard_course_details(self):
        self.element_is_clickable(self.locators.HARD_COURSE_CARD_DETAILS_BUTTON).click()

    @allure.step('Close hard course modal')
    def close_hard_course_modal(self):
        self.element_is_clickable(self.locators.CARD_MODAL_CLOSE_BUTTON).click()

    @property
    def hard_course_card_header(self):
        return self.element_is_visible(self.locators.HARD_COURSE_CARD_HEADER).text

    @property
    def hard_course_modal_header(self):
        return self.element_is_visible(self.locators.CARD_MODAL_HEADER).text

    @property
    def hard_course_modal_is_visible(self):
        try:
            self.element_is_visible(self.locators.CARD_MODAL, 5)
            return True
        except TimeoutException:
            return False
        
    @property
    def card_modal_result_message(self):
        return self.element_is_visible(self.locators.CARD_MODAL_RESULT_MESSAGE).text

    @allure.step('Open dynamic modal')
    def open_dynamic_modal(self):
        self.element_is_clickable(self.locators.OPEN_DYNAMIC_MODAL_BUTTON).click()

    @allure.step('Confirm action')
    def confirm_action(self):
        self.element_is_clickable(self.locators.DYNAMIC_MODAL_CONFIRM_BUTTON).click()

    @property
    def dynamic_modal_result_message(self):
        return self.element_is_visible(self.locators.DYNAMIC_MODAL_RESULT_MESSAGE).text

    @allure.step('Open challenge modal')
    def open_challenge_modal(self):
        self.element_is_clickable(self.locators.OPEN_CHALLENGE_MODAL_BUTTON).click()

    @allure.step('Accept terms')
    def accept_terms(self):
        self.element_is_clickable(self.locators.CHALLENGE_MODAL_ACCEPT_BUTTON).click()
    
    @allure.step('Click outside challenge modal')
    def click_outside_challenge_modal(self):
        self.click_outside_element(self.locators.CHALLENGE_MODAL)

    @property
    def challenge_result_message(self):
        return self.element_is_visible(self.locators.CHALLENGE_MODAL_RESULT_MESSAGE).text

    @property
    def challenge_modal_is_visible(self):
        try:
            self.element_is_visible(self.locators.CHALLENGE_MODAL, 5)
            return True
        except TimeoutException:
            return False

