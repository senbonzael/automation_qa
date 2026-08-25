from selenium.common import ElementNotInteractableException, TimeoutException
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from locators.elements_locators import AlertsDialogsPageLocators, DataTablePageLocators, DatePickerPageLocators, DropdownPageLocators, FormsPageLocators, InputPageLocators, IFramesPageLocators, ModalWindowsPageLocators, RadioPageLocators, MultiSelectLocators, TabsWindowsPageLocators, ButtonsPageLocators, LinksPageLocators, UploadPageLocators, DynamicWaitsPageLocators
from selenium.webdriver.support.color import Color
import requests
import random
from datetime import datetime
from pathlib import Path


class FormsPage(BasePage):

    PAGE_URL = '/forms'
    locators = FormsPageLocators()

    def __init__(self, driver):
        super().__init__(driver)
    
    def open(self):
        return super().open(self.PAGE_URL)

    # F01
    def enter_email(self, email=None):
        self.element_is_clickable(self.locators.EMAIL).send_keys(email)

    def enter_password(self, password=None):
        self.element_is_clickable(self.locators.PASSWORD).send_keys(password)

    def login(self):
        self.element_is_clickable(self.locators.LOGIN_BUTTON).click()

    def reset_login(self):
        self.element_is_clickable(self.locators.LOGIN_RESET).click()

    @property
    def entered_email(self):
        return self.element_is_visible(self.locators.EMAIL).get_attribute('value')

    @property
    def entered_password(self):
        return self.element_is_visible(self.locators.PASSWORD).get_attribute('value')

    @property
    def login_success_message(self):
        try:
            return self.element_is_visible(self.locators.LOGIN_SUCCESS).text
        except TimeoutException:
            return None

    @property
    def email_error(self):
        try:
            return self.element_is_visible(self.locators.EMAIL_ERROR).text
        except TimeoutException:
            return None

    # F02
    def enter_phone(self, phone):
        self.element_is_clickable(self.locators.PHONE).send_keys(phone) 

    def fill_details_form_fields(self, person):
        self.element_is_clickable(self.locators.FIRST_NAME).send_keys(person.first_name)
        self.element_is_clickable(self.locators.LAST_NAME).send_keys(person.last_name)
        self.enter_phone(person.phone)
        self.element_is_clickable(self.locators.DATE_OF_BIRTH).send_keys(person.date_of_birth)
        gender = random.choice(self.elements_are_present(self.locators.GENDER_RADIOS))
        self.element_is_clickable(gender).click()

    def save_details(self):
        self.element_is_clickable(self.locators.SAVE_DETAILS_BUTTON).click()

    @property
    def entered_first_name(self):
        return self.element_is_visible(self.locators.FIRST_NAME).get_attribute('value')

    @property
    def entered_last_name(self):
        return self.element_is_visible(self.locators.LAST_NAME).get_attribute('value')

    @property
    def details_success_message(self):
        try:
            return self.element_is_visible(self.locators.DETAILS_SUCCESS).text
        except TimeoutException:
            return None

    @property
    def phone_error(self):
        try:
            return self.element_is_visible(self.locators.PHONE_ERROR).text
        except TimeoutException:
            return None

    # F03
    def fill_address_form_fields(self, person):
        dropdown = self.dropdown(self.locators.COUNTRY)
        dropdown.select_by_visible_text(random.choice([country.text for country in dropdown.options[1:]]))
        self.element_is_clickable(self.locators.CITY).send_keys(person.city)

    def save_address(self):
        self.element_is_clickable(self.locators.SAVE_ADDRESS_BUTTON).click()

    @property
    def entered_city(self):
        return self.element_is_visible(self.locators.CITY).get_attribute('value')

    @property
    def selected_country(self):
        return self.dropdown(self.locators.COUNTRY).first_selected_option.text

    @property
    def address_success_message(self):
        try:
            return self.element_is_visible(self.locators.ADDRESS_SUCCESS).text
        except TimeoutException:
            return None

    # F04
    def select_random_interests(self):
        interests = [interest.text for interest in self.elements_are_visible(self.locators.INTERESTS_TITLES)]
        interests_to_select = random.choices(interests, k=random.randrange(1, len(interests)+1))
        for item in interests_to_select:
            self.element_is_clickable(self.locators.interests_checkbox(item)).click()

    def save_interests(self):
        self.element_is_clickable(self.locators.SAVE_INTERESTS_BUTTON).click()

    def reset_interests(self):
        self.element_is_clickable(self.locators.INTERESTS_RESET).click()

    @property
    def selected_interests(self):
        all_interests = self.elements_are_present(self.locators.INTERESTS_TITLES)
        return [interest.text for interest in all_interests if self.element_is_clickable(self.locators.interests_checkbox(interest.text)).is_selected()]

    @property
    def interests_success_message(self):
        try:
            return self.element_is_visible(self.locators.INTERESTS_SUCCESS).text
        except TimeoutException:
            return None

    # F05
    def enter_account_password(self, password):
        self.element_is_clickable(self.locators.ACCOUNT_PASSWORD).send_keys(password)

    def enter_account_confirm_password(self, password):
        self.element_is_clickable(self.locators.ACCOUNT_CONFIRM_PASSWORD).send_keys(password)

    def check_agree(self):
        self.element_is_clickable(self.locators.AGREE_CHECKBOX).click()

    def submit(self):
        self.element_is_clickable(self.locators.SUBMIT_BUTTON).click()

    @property
    def account_setup_success_message(self):
        try:
            return self.element_is_visible(self.locators.ACCOUNT_SETUP_SUBMITTED).text
        except TimeoutException:
            return None

    @property
    def account_password_error(self):
        try:
            return self.element_is_visible(self.locators.ACCOUNT_PASSWORD_ERROR).text
        except TimeoutException:
            return None

    @property
    def confirm_password_error(self):
        try:
            return self.element_is_visible(self.locators.ACCOUNT_CONFIRM_PASSWORD_ERROR).text
        except TimeoutException:
            return None

    def submit_all_forms(self):
        self.login()
        self.save_details()
        self.save_address()
        self.save_interests()
        self.submit()

    @property
    def all_alerts(self):
        return [alert.text for alert in self.elements_are_visible(self.locators.ALERTS)]


class MultiSelectPage(BasePage):

    PAGE_URL = '/multi-select'
    locators = MultiSelectLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)

    def scenario1_select_option(self, option_text):
        self.dropdown(self.locators.SCENARIO1_MULTISELECT).select_by_visible_text(option_text)

    @property
    def scenario1_selected_options(self):
        return [option.text for option in self.dropdown(self.locators.SCENARIO1_MULTISELECT).all_selected_options]

    def scenario2_select_options(self, option_text_list):
        for option in option_text_list:
            self.dropdown(self.locators.SCENARIO2_MULTISELECT).select_by_visible_text(option)

    @property
    def scenario2_selected_options(self):
        return [option.text for option in self.dropdown(self.locators.SCENARIO2_MULTISELECT).all_selected_options]

    def scenario3_preselect_all(self):
        self.element_is_clickable(self.locators.PRESELECT_ALL_BUTTON).click()

    def scenario3_deselect_option(self, option_text):
        self.dropdown(self.locators.SCENARIO3_MULTISELECT).deselect_by_visible_text(option_text)

    @property
    def scenario3_selected_options(self):
        return [option.text for option in self.dropdown(self.locators.SCENARIO3_MULTISELECT).all_selected_options]

    def scenario4_open_multiselect(self):
        self.element_is_clickable(self.locators.SCENARIO4_SELECT_FRAMEWORKS_BUTTON).click()

    def scenario4_select_option(self, option_text):
        self.element_is_clickable(self.locators.scenario4_option(option_text)).click()

    def scenario4_option_is_selected(self, option_text):
        return self.element_is_visible(self.locators.scenario4_option(option_text)).get_attribute("aria-selected") == 'true'

    @property
    def scenario4_dropdown_is_visible(self):
        try:
            self.element_is_visible(self.locators.SCENARIO4_SELECT_PANEL)
            return True
        except TimeoutException:
            return False

    def scenario5_open_multiselect(self):
        self.element_is_clickable(self.locators.SCENARIO5_SELECT_FRAMEWORKS_BUTTON).click()

    @property
    def scenario5_options(self):
        return [option.text for option in self.elements_are_visible(self.locators.SCENARIO5_OPTIONS)]

    def scenario5_select_all(self):
        self.element_is_clickable(self.locators.SCENARIO5_SELECT_ALL_BUTTON).click()

    def scenario5_clear_all(self):
        self.element_is_clickable(self.locators.SCENARIO5_CLEAR_ALL_BUTTON).click()
        
    @property
    def scenario5_all_options_are_selected(self):
        return all(option.get_attribute('aria-selected')=='true' for option in self.elements_are_visible(self.locators.SCENARIO5_OPTIONS))

    @property
    def scenario5_no_option_selected(self):
        return all(option.get_attribute('aria-selected')=='false' for option in self.elements_are_visible(self.locators.SCENARIO5_OPTIONS))

    @property
    def scenario5_count(self):
        button_text = self.element_is_visible(self.locators.SCENARIO5_SELECT_FRAMEWORKS_BUTTON).text
        try:
            return int(button_text.split()[0])
        except ValueError:
            return 0

    def scenario6_remove_tag(self, tag_text):
        self.element_is_clickable(self.locators.scenario6_tag_remove_button(tag_text)).click()

    def scenario6_tag_is_present(self, tag_text):
        try:
            self.element_is_visible(self.locators.scenario6_tag(tag_text))
            return True
        except TimeoutException:
            return False

    def scenario7_search(self, text):
        self.element_is_clickable(self.locators.SCENARIO7_SEARCH).send_keys(text)
        
    def scenario7_select_all_filtered_options(self):
        options = self.elements_are_visible(self.locators.SCENARIO7_FILTERED_OPTIONS)
        for option in options:
            option.click()

    @property
    def scenario7_filtered_options(self):
        return [option.text.split('\n')[1] for option in self.elements_are_visible(self.locators.SCENARIO7_FILTERED_OPTIONS)]

    @property
    def scenario7_chosen(self):
        return [option.text for option in self.elements_are_visible(self.locators.SCENARIO7_CHOSEN_OPTIONS)]


class RadioPage(BasePage):

    PAGE_URL = '/radio-checkbox'
    locators = RadioPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)

    def click_terms_checkbox(self):
        self.element_is_clickable(self.locators.TERMS_CHECKBOX).click()

    @property
    def terms_are_accepted(self):
        return self.element_is_present(self.locators.TERMS_CHECKBOX).is_selected()

    def select_plan_radiobutton(self, plan:str):
        self.element_is_clickable(self.locators.plan_radiobutton(plan)).click()

    def plan_radiobutton_is_selected(self, plan:str):
        return self.element_is_present(self.locators.plan_radiobutton(plan)).is_selected()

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
    
    def try_check_disabled_checkbox(self):
        try:
            self.element_is_clickable(self.locators.DISABLED_CHECKBOX)
        except TimeoutException:
            pass

    def try_check_disabled_radiobutton(self):
        try:
            self.element_is_clickable(self.locators.DISABLED_RADIOBUTTON)
        except TimeoutException:
            pass
   

class ButtonsPage(BasePage):

    locators = ButtonsPageLocators()
    PAGE_URL = '/buttons'

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)
    
    def click_go_home(self):
        return self.element_is_clickable(self.locators.HOME_BUTTON).click()

    @property
    def go_home_result_message(self):
        return self.element_is_visible(self.locators.GO_HOME_RESULT).text

    @property
    def home_button_label_text(self):
        return self.element_is_visible(self.locators.HOME_BUTTON).text
    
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

    def click_find_my_color(self):
        self.element_is_clickable(self.locators.COLOR_BUTTON).click()

    @property
    def color_result(self):
        return self.element_is_visible(self.locators.COLOR_RESULT).text.replace('Background: ', '')

    @property
    def color_button_rgb(self):
        rgba = self.element_is_present(self.locators.COLOR_BUTTON).value_of_css_property('background-color')
        return Color.from_string(rgba).rgb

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

    def click_and_hold_button(self, hold_time):
        button = self.element_is_clickable(self.locators.HOLD_BUTTON)
        self.action.move_to_element(button).click_and_hold().pause(hold_time).release().perform()

    @property
    def click_and_hold_result_message(self):
        return self.element_is_visible(self.locators.HOLD_RESULT).text

    def double_click_button(self):
        self.action.double_click(self.element_is_clickable(self.locators.DOUBLE_CLICK_BUTTON)).perform()

    @property
    def double_click_result_message(self):
        return self.element_is_visible(self.locators.DOUBLE_CLICK_RESULT).text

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

    def hover_on_color_button(self):
        self.action.move_to_element(self.element_is_visible(self.locators.COLOR_BUTTON)).perform()


class LinksPage(BasePage):

    PAGE_URL = '/links'
    locators = LinksPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)

    def open_about_us_link(self):
        self.element_is_clickable(self.locators.ABOUT_US_LINK).click()

    @property
    def about_us_link_url(self):
        return self.element_is_present(self.locators.ABOUT_US_LINK).get_attribute('href')

    @property
    def about_us_link_target(self):
        return self.element_is_present(self.locators.ABOUT_US_LINK).get_attribute('target')

    def open_and_switch_to_selenium_course_link(self):
        self.click_and_switch_to_new_tab(self.locators.SELENIUM_COURSE_LINK)

    @property
    def selenium_course_link_url(self):
        return self.element_is_present(self.locators.SELENIUM_COURSE_LINK).get_attribute('href')

    @property
    def selenium_course_link_target(self):
        return self.element_is_present(self.locators.SELENIUM_COURSE_LINK).get_attribute('target')

    def get_broken_link_status_code(self):
        link = self.element_is_present(self.locators.BROKEN_LINK).get_attribute('href')
        return requests.get(link).status_code

    def click_anchor_link(self):
        self.element_is_clickable(self.locators.ANCHOR_LINK).click()

    @property
    def anchor_href(self):
        return self.element_is_present(self.locators.ANCHOR_LINK).get_attribute('href')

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
    

class UploadPage(BasePage):

    PAGE_URL = '/file-upload'
    locators = UploadPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)

    def upload_single_file(self, path: Path):
        input_button = self.element_is_present(self.locators.SINGLE_FILE_UPLOAD)
        input_button.send_keys(str(path))
        return path.name

    @property
    def single_file_upload_result(self):
        return self.element_is_visible(self.locators.SINGLE_FILE_UPLOAD_RESULT).text

    def upload_multiple_files(self, test_files_folder: Path):
        files = list(test_files_folder.iterdir())
        file_paths = '\n'.join(str(file) for file in files)
        file_names = [file.name for file in files]

        input_button = self.element_is_present(self.locators.MULTIPLE_FILES_UPLOAD)
        input_button.send_keys(file_paths)
        return file_names

    @property
    def multiple_files_upload_result(self):
        result_text = self.element_is_visible(self.locators.MULTIPLE_FILES_UPLOAD_RESULT).text
        try:    
            return result_text, int(result_text.split()[0])
        except (ValueError, IndexError):
            raise ValueError('Couldn\'t find upload count in result text')


class DynamicWaitsPage(BasePage):

    PAGE_URL = '/dynamic-waits'
    locators = DynamicWaitsPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)
    
    def click_trigger_button(self):
        self.element_is_clickable(self.locators.TRIGGER_DELAY_BUTTON).click()

    def wait_for_delayed_element(self, timeout): 
        try:
            return self.element_is_visible(self.locators.DELAYED_ELEMENT, timeout)
        except TimeoutException:
            return None
    
    def click_trigger_spinner_button(self):
        self.element_is_clickable(self.locators.TRIGGER_SPINNER_BUTTON).click()

    def wait_for_loading_success_message(self):
        self.element_is_not_visible(self.locators.SPINNER, error_message='Spinner did not disappear')
        try:
            return self.element_is_visible(self.locators.SPINNER_LOAD_SUCCESS, 1)
        except TimeoutException:
            return None

    def click_error_toast_button(self):
        self.element_is_clickable(self.locators.ERROR_TOAST_BUTTON).click()
        
    def click_success_toast_button(self):
        self.element_is_clickable(self.locators.SUCCESS_TOAST_BUTTON).click()        
        
    @property
    def toast_message(self):
        return self.element_is_visible(self.locators.TOAST_MESSAGE).text
    
    def click_start_counter_button(self):
        self.element_is_clickable(self.locators.START_COUNTER_BUTTON).click()

    def wait_for_counter_to_reach_five(self):
        return self.element_contains_text('5', self.locators.COUNTER, error_message='Counter did not reach 5')
    
    def click_arm_button(self):
        self.element_is_clickable(self.locators.ARM_BUTTON).click()

    @property
    def submit_button_is_enabled(self):
        try:
            self.element_is_clickable(self.locators.SUBMIT_BUTTON, 3)
            return True
        except TimeoutException:
            return False
        
    def click_submit_button_and_get_result(self):
        self.element_is_present(self.locators.SUBMIT_BUTTON).click()
        return self.element_is_visible(self.locators.SUBMIT_RESULT).text


class TabsWindowsPage(BasePage):

    PAGE_URL = '/tabs-windows'
    locators = TabsWindowsPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)

    def open_scenario1_link(self):
        self.element_is_clickable(self.locators.OPEN_LINK_BUTTON).click()
    
    def open_and_switch_to_scenario3_link(self):
        self.click_and_switch_to_new_tab(
            self.locators.OPEN_AND_RETURN_BUTTON
        )

    @property
    def return_message(self):
        return self.element_is_visible(self.locators.RETURN_MESSAGE).text
    
    def open_and_switch_to_scenario4_link(self):
        self.click_and_switch_to_new_tab(
            self.locators.OPEN_AND_ASSERT_BUTTON
        )

    @property
    def scenario4_link_url(self):
        return self.element_is_present(self.locators.OPEN_AND_ASSERT_BUTTON).get_attribute('href')

    def open_and_switch_to_scenario5_link(self):
        self.click_and_switch_to_new_tab(self.locators.OPEN_AND_CLOSE_TAB_BUTTON)

    def go_to_original_tab(self):
        original_tab = self.opened_tabs[0]
        self.driver.switch_to.window(original_tab)

    
class AlertsDialogsPage(BasePage):

    # МОЖЕТ БЫТЬ УБРАТЬ ПОВТОРЕНИЯ
    # И ПОМЕНЯТЬ НАЗВАНИЯ МЕТОДОВ НАЖАТИЯ КНОПОК

    PAGE_URL = '/alerts-dialogs'
    locators = AlertsDialogsPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)
 
    def open_info_dialog(self):
        self.element_is_clickable(self.locators.INFO_DIALOG_BUTTON).click()          
        return self.element_is_visible(self.locators.INFO_DIALOG, error_message='Info dialog did not appear')
    
    def close_info_dialog(self):
        self.element_is_clickable(self.locators.INFO_DIALOG_CLOSE_BUTTON).click()
        self.element_is_not_visible(self.locators.INFO_DIALOG, error_message= 'Info dialog did not disappear')

    @property
    def info_dialog_title(self):
        return self.element_is_visible(self.locators.INFO_DIALOG_TITLE).text

    @property
    def info_dialog_result_message(self):
        return self.element_is_visible(self.locators.CLOSE_INFO_DIALOG_RESULT).text

    def open_confirm_dialog(self):
        self.element_is_clickable(self.locators.CONFIRM_DIALOG_BUTTON).click()
        return self.element_is_visible(self.locators.CONFIRM_DIALOG, error_message='Confirm dialog did not appear')

    def confirm(self):
        self.element_is_clickable(self.locators.CONFIRM_DIALOG_OK_BUTTON).click()
        self.element_is_not_present(self.locators.CONFIRM_DIALOG, error_message='Confirm dialog is still in the DOM')

    @property
    def confirm_dialog_result_message(self):
        return self.element_is_visible(self.locators.CONFIRM_RESULT).text

    def open_delete_dialog(self):
        self.element_is_clickable(self.locators.DELETE_DIALOG_BUTTON).click()
        return self.element_is_visible(self.locators.DELETE_DIALOG, error_message='Delete dialog did not appear')

    def delete_account(self):
        self.element_is_clickable(self.locators.DELETE_ACCOUNT_BUTTON).click()
        self.element_is_not_visible(self.locators.DELETE_DIALOG, error_message = 'Delete dialog did not disappear')

    @property
    def delete_dialog_result_message(self):
        return self.element_is_visible(self.locators.DELETE_RESULT).text

    def open_keyboard_dialog(self):
        self.element_is_clickable(self.locators.KEYBOARD_DIALOG_BUTTON).click()
        return self.element_is_visible(self.locators.KEYBOARD_DIALOG, error_message='Keyboard dialog did not appear')

    def escape(self):
        self.action.send_keys(Keys.ESCAPE).perform()
        self.element_is_not_visible(self.locators.KEYBOARD_DIALOG, error_message = 'Keyboard dialog did not disappear')

    @property
    def keyboard_dialog_result_message(self):
        return self.element_is_visible(self.locators.ESCAPE_RESULT).text

    def open_session_expiring_dialog(self):
        self.element_is_clickable(self.locators.SESSION_EXPIRING_DISMISS_BUTTON).click()
        return self.element_is_visible(self.locators.DISMISS_DIALOG, error_message='Dismiss dialog did not appear')

    @property
    def dismiss_dialog_data_notif_id(self):
        return self.element_is_visible(self.locators.DISMISS_DIALOG).get_attribute('data-notif-id')

    @property
    def dismiss_dialog_title(self):
        return self.element_is_visible(self.locators.DISMISS_DIALOG_TITLE).text

    def dismiss(self):
        self.element_is_clickable(self.locators.DISMISS_BUTTON).click()
        self.element_is_not_visible(self.locators.DISMISS_DIALOG, error_message='Dismiss dialog did not disappear')

    @property
    def dismiss_dialog_result_message(self):
        return self.element_is_visible(self.locators.DISMISS_RESULT).text


class IFramesPage(BasePage):

    PAGE_URL = '/iframes'
    locators = IFramesPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)

    def go_to_basic_iframe(self):
        self.switch_to_iframe(self.locators.BASIC_IFRAME)

    def enter_the_name(self, name):
        self.element_is_clickable(self.locators.NAME_INPUT).send_keys(name)

    def submit_name(self):
        self.element_is_clickable(self.locators.SUBMIT_NAME_BUTTON).click()

    @property
    def submit_result_message(self):
        return self.element_is_visible(self.locators.SUBMIT_NAME_RESULT).text

    def go_to_language_prefs_iframe(self):
        self.switch_to_iframe(self.locators.LANGUAGE_PREFS_IFRAME)

    def select_dropdown_option(self, option):
        dropdown = self.dropdown(self.locators.LANGUAGE_DROPDOWN)
        if option == 'random':
            option = random.choice([option.text for option in dropdown.options][1:])
        dropdown.select_by_visible_text(option)

    @property
    def dropdown_selected_option(self):
        dropdown = self.dropdown(self.locators.LANGUAGE_DROPDOWN)
        return dropdown.first_selected_option.text

    @property
    def dropdown_selected_value(self):
        dropdown = self.dropdown(self.locators.LANGUAGE_DROPDOWN)
        return dropdown.first_selected_option.get_attribute('value')

    def agree_to_terms(self):
        self.element_is_clickable(self.locators.AGREE_CHECKBOX).click()

    @property
    def agreed(self):
        return self.element_is_visible(self.locators.AGREE_CHECKBOX).is_selected()

    def save_prefs(self):
        self.element_is_clickable(self.locators.SAVE_PREFS_BUTTON).click()

    @property
    def save_prefs_result_message(self):
        return self.element_is_visible(self.locators.SAVE_PREFS_RESULT).text

    def go_to_multi_iframe(self, num):
        self.switch_to_iframe(self.locators.MULTI_IFRAMES[num])

    @property
    def multi_iframe_title(self):
        return self.element_is_visible(self.locators.MULTI_IFRAME_TITLE).text.lower()

    def click_button_in_multi_iframe(self):
        self.element_is_clickable(self.locators.MULTI_BUTTON).click()

    @property
    def multi_iframe_result_message(self):
        return self.element_is_visible(self.locators.MULTI_RESULT).text.lower()

    def open_nested_iframe(self):
        self.switch_to_iframe(self.locators.OUTER_IFRAME)
        self.switch_to_iframe(self.locators.INNER_IFRAME)
        
    def enter_secret_code(self, secret_code):
        self.element_is_clickable(self.locators.SECRET_CODE_INPUT).send_keys(secret_code)
        
    def unlock(self):
        self.element_is_clickable(self.locators.UNLOCK_BUTTON).click()
        
    @property
    def nested_iframe_result(self):
        return self.element_is_visible(self.locators.NESTED_FRAME_RESULT).text
        
    def open_dynamic_iframe(self):
        self.switch_to_iframe(self.locators.DYNAMIC_CONTENT_IFRAME)
        
    def wait_for_dynamic_content(self):
        self.element_is_visible(self.locators.REVEAL_SECRET_BUTTON)
        
    def enter_reveal_code(self, reveal_code):
        self.element_is_clickable(self.locators.REVEAL_CODE_INPUT).send_keys(reveal_code)
        
    def reveal_secret(self):
        self.element_is_clickable(self.locators.REVEAL_SECRET_BUTTON).click()
        
    @property
    def dynamic_iframe_result(self):
        return self.element_is_visible(self.locators.DYNAMIC_CONTENT_IFRAME_RESULT).text
        
    def open_validation_iframe(self):
        self.switch_to_iframe(self.locators.VALIDATION_IFRAME)
        
    def register(self):
        self.element_is_clickable(self.locators.REGISTER_BUTTON).click()
        
    @property
    def errors(self):
        return [error.text for error in self.elements_are_visible(self.locators.ERRORS)]


class InputPage(BasePage):

    PAGE_URL = '/input-fields'
    locators = InputPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)

    def enter_movie_name(self, movie):
        self.element_is_clickable(self.locators.MOVIE_FIELD).send_keys(movie)

    @property
    def movie_field_value(self):
        return self.element_is_visible(self.locators.MOVIE_FIELD).get_attribute('value')

    def click_submit(self):
        self.element_is_clickable(self.locators.SUBMIT_BUTTON).click()

    @property
    def movie_result_message(self):
        return self.element_is_visible(self.locators.MOVIE_RESULT).text
    
    @property
    def append_result_message(self):
        return self.element_is_visible(self.locators.APPEND_RESULT).text

    def append_text(self, text):
        self.element_is_clickable(self.locators.APPEND_FIELD).send_keys(text)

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

    def type_into_readonly_field(self, text):
        try:
            self.element_is_visible(self.locators.READONLY_FIELD).send_keys(text)
        except ElementNotInteractableException:
            pass


class DropdownPage(BasePage):

    PAGE_URL = '/dropdowns'
    locators = DropdownPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)

    def select_fruit_by_text(self, text):
        self.dropdown(self.locators.FRUIT_DROPDOWN).select_by_visible_text(text)
        
    @property
    def selected_fruit_result(self):
        return self.element_is_visible(self.locators.FRUIT_RESULT).text
        
    def select_country_by_value(self, value):
        self.dropdown(self.locators.COUNTRY_DROPDOWN).select_by_value(value)
        
    @property
    def selected_country(self):
        return self.dropdown(self.locators.COUNTRY_DROPDOWN).first_selected_option.text
        
    @property
    def all_language_options(self):
        return [option.text for option in self.dropdown(self.locators.LANGUAGE_DROPDOWN).options]
        
    def select_language_by_text(self, text):
        self.dropdown(self.locators.LANGUAGE_DROPDOWN).select_by_visible_text(text)
        
    @property
    def selected_language_result(self):
        return self.element_is_visible(self.locators.LANGUAGE_RESULT).text
        
    def select_superhero_by_text(self, text):
        self.dropdown(self.locators.SUPERHEROES_DROPDOWN).select_by_visible_text(text)
        
    @property
    def selected_superheroes(self):
        return [option.text for option in self.dropdown(self.locators.SUPERHEROES_DROPDOWN).all_selected_options]
        
    def open_priority_dropdown(self):
        self.element_is_clickable(self.locators.PRIORITY_BUTTON).click()
        
    @property
    def priority_listbox_is_visible(self):
        try:
            self.element_is_visible(self.locators.PRIORITY_LISTBOX, 5)
            return True
        except TimeoutException:
            return False
        
    def choose_priority(self, priority:str):
        self.element_is_clickable(self.locators.priority_option(priority.lower())).click()
        
    @property
    def selected_priority_result(self):
        return self.element_is_visible(self.locators.PRIORITY_RESULT).text
        
    def fill_city_combobox(self, text):
        self.element_is_clickable(self.locators.CITY_COMBOBOX).send_keys(text)
        
    @property
    def city_visible_options(self):
        return [option.text for option in self.elements_are_visible(self.locators.VISIBLE_CITY_LIST)]


class ModalWindowsPage(BasePage):
    
    PAGE_URL = '/modals'
    locators = ModalWindowsPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)

    def open_simple_modal(self):
        self.element_is_clickable(self.locators.OPEN_SIMPLE_MODAL_BUTTON).click()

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

    def open_hard_course_details(self):
        self.element_is_clickable(self.locators.HARD_COURSE_CARD_DETAILS_BUTTON).click()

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

    def open_dynamic_modal(self):
        self.element_is_clickable(self.locators.OPEN_DYNAMIC_MODAL_BUTTON).click()

    def confirm_action(self):
        self.element_is_clickable(self.locators.DYNAMIC_MODAL_CONFIRM_BUTTON).click()

    @property
    def dynamic_modal_result_message(self):
        return self.element_is_visible(self.locators.DYNAMIC_MODAL_RESULT_MESSAGE).text

    def open_challenge_modal(self):
        self.element_is_clickable(self.locators.OPEN_CHALLENGE_MODAL_BUTTON).click()

    def accept_terms(self):
        self.element_is_clickable(self.locators.CHALLENGE_MODAL_ACCEPT_BUTTON).click()
    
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


class DataTablePage(BasePage):

    PAGE_URL = '/data-table'
    locators = DataTablePageLocators()
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def open(self):
        return super().open(self.PAGE_URL)

    @property
    def all_headers(self):
        headers = self.elements_are_visible(self.locators.HEADERS)
        return [header.text.split('\n')[0] for header in headers]

    def cell(self, row_num, column_num):
        return self.element_is_visible(self.locators.cell(row_num, column_num), error_message='No such cell').text
        
    def row(self, row_num):
        return self.element_is_visible(self.locators.row(row_num), error_message='No such row').text

    def column(self, column_num):
        column_cells = self.elements_are_visible(self.locators.column(column_num), error_message='No such column')
        return [cell.text for cell in column_cells]

    def count_rows(self):
        try:
            return len(self.elements_are_visible(self.locators.ROWS))
        except TimeoutException:
            return 0

    @property
    def books_count(self):
        return int(self.element_is_visible(self.locators.BOOKS_COUNT).text.split()[0])
        
    def table_search(self, text):
        self.element_is_clickable(self.locators.SEARCH).send_keys(text)

    def count_pages(self):
        return len(self.elements_are_visible(self.locators.PAGES))
    
    def go_to_page(self, page_num):
        self.element_is_clickable(self.locators.page(page_num), error_message='No such page').click()

    def page_is_current(self, page_num):
        return self.element_is_visible(self.locators.page(page_num)).get_attribute('aria-current') == 'page'
        
    def sort(self, column_num):
        self.element_is_clickable(self.locators.header(column_num), error_message='Can\'t sort by this column').click()

    def column_sort_type(self, column_num):
        return self.element_is_visible(self.locators.header(column_num)).get_attribute('aria-sort') 

    def edit_row(self, row_num):
        self.element_is_clickable(self.locators.edit_button(row_num), error_message='No such row').click()

    @property
    def edit_dialog_is_visible(self):
        try:
            self.element_is_visible(self.locators.EDIT_DIALOG)
            return True
        except TimeoutException:
            return False

    def edit_book_name(self, new_book_name):
        name_input = self.element_is_clickable(self.locators.EDIT_BOOK_NAME)
        name_input.clear()
        name_input.send_keys(new_book_name)

    def save_changes(self):
        self.element_is_clickable(self.locators.EDIT_BOOK_SAVE).click()

    def add_new_book(self):
        self.element_is_clickable(self.locators.ADD_BOOK_BUTTON).click()

    @property
    def new_book_dialog_is_visible(self):
        try:
            self.element_is_visible(self.locators.NEW_BOOK_DIALOG)
            return True
        except TimeoutException:
            return False

    def fill_new_book_required_fields(self, book):
        self.element_is_clickable(self.locators.NEW_BOOK_NAME).send_keys(book.name)
        self.element_is_clickable(self.locators.NEW_BOOK_AUTHOR).send_keys(book.author)
        self.dropdown(self.locators.NEW_BOOK_GENRE).select_by_visible_text(book.genre)

    def save_new_book(self):
        self.element_is_clickable(self.locators.SAVE_NEW_BOOK).click()

    def delete_row(self, row_num):
        self.element_is_clickable(self.locators.delete_button(row_num), error_message='No such row').click()

    @property
    def delete_dialog_is_visible(self):
        try:
            self.element_is_visible(self.locators.DELETE_DIALOG)
            return True
        except TimeoutException:
            return False

    def confirm_delete(self):
        self.element_is_clickable(self.locators.CONFIRM_DELETE).click()


class DatePickerPage(BasePage):

    PAGE_URL = '/date-picker'
    locators = DatePickerPageLocators()
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def open(self):
        page = super().open(self.PAGE_URL)
        self.wait_for_page_load()
        return page

    @staticmethod
    def format_date(date):
        """Formatting date from YYYY-MM-DD to DD-MM-YYYY
        
        Args:
            date (str): YYYY-MM-DD format

        Returns:
            date (str): DD-MM-YYYY format
        """
        return datetime.strptime(date, '%Y-%m-%d').strftime('%d-%m-%Y')

    def enter_basic_date(self, date):
        self.element_is_present(self.locators.BASIC_DATE_INPUT).send_keys(self.format_date(date))

    @property
    def selected_basic_date(self):
        return self.element_is_present(self.locators.BASIC_DATE_INPUT).get_attribute('value')

    def click_pick_a_date(self):
        self.element_is_clickable(self.locators.PICK_A_DATE_BUTTON).click()

    def calendar_select_date(self, date):
        date_formatted = datetime.strptime(date, '%Y-%m-%d')
        month_year = date_formatted.strftime('%B %Y')
        direction = self.locators.CALENDAR_PREVIOUS if date_formatted < datetime.now() else self.locators.CALENDAR_NEXT
        while self.element_is_visible(self.locators.CALENDAR_HEADER).text != month_year:
            self.element_is_clickable(direction).click()
        self.element_is_clickable(self.locators.calendar_date(date)).click()

    @property
    def calendar_panel_is_visible(self):
        try:
            self.element_is_visible(self.locators.CALENDAR_PANEL)
            return True
        except TimeoutException:
            return False
        
    @property
    def calendar_select_result(self):
        return self.element_is_visible(self.locators.CALENDAR_RESULT).text
    
    def range_select_start_date(self, date):
        self.element_is_clickable(self.locators.RANGE_START_INPUT).send_keys(self.format_date(date))

    def range_select_end_date(self, date):
        self.element_is_clickable(self.locators.RANGE_END_INPUT).send_keys(self.format_date(date))

    @property
    def range_select_result(self):
        return self.element_is_visible(self.locators.RANGE_RESULT).text

    def book_appointment_select_date(self, date):
        self.element_is_clickable(self.locators.BOOK_APPOINTMENT_INPUT).send_keys(date)

    @property
    def book_appointment_select_result(self):
        return self.element_is_visible(self.locators.BOOK_APPOINTMENT_RESULT).text
