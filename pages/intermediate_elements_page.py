from selenium.common import TimeoutException
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from locators.intermediate_elements_locators import AlertsDialogsPageLocators, DataTablePageLocators, DatePickerPageLocators, FormsPageLocators, IFramesPageLocators, MultiSelectPageLocators, TabsWindowsPageLocators, UploadPageLocators
import random
from datetime import datetime
from pathlib import Path
import allure


class FormsPage(BasePage):

    PAGE_URL = '/forms'
    locators = FormsPageLocators()

    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step('Open the Forms page')
    def open(self):
        return super().open(self.PAGE_URL)

    @allure.step('Enter email')
    def enter_email(self, email=None):
        self.element_is_clickable(self.locators.EMAIL).send_keys(email)

    @allure.step('Enter password')
    def enter_password(self, password=None):
        self.element_is_clickable(self.locators.PASSWORD).send_keys(password)

    @allure.step('Login')
    def login(self):
        self.element_is_clickable(self.locators.LOGIN_BUTTON).click()

    @allure.step('Reset login form')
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

    @allure.step('Enter phone number')
    def enter_phone(self, phone):
        self.element_is_clickable(self.locators.PHONE).send_keys(phone) 

    def fill_details_form_fields(self, person):
        with allure.step('Enter first name'):
            self.element_is_clickable(self.locators.FIRST_NAME).send_keys(person.first_name)
        with allure.step('Enter last name'):
            self.element_is_clickable(self.locators.LAST_NAME).send_keys(person.last_name)
        self.enter_phone(person.phone)
        with allure.step('Enter date of birth'):
            self.element_is_clickable(self.locators.DATE_OF_BIRTH).send_keys(person.date_of_birth)
        with allure.step('Select random gender'):
            gender = random.choice(self.elements_are_present(self.locators.GENDER_RADIOS))
            self.element_is_clickable(gender).click()

    @allure.step('Save details')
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

    def fill_address_form_fields(self, person):
        with allure.step('Select random country'):
            dropdown = self.dropdown(self.locators.COUNTRY)
            dropdown.select_by_visible_text(random.choice([country.text for country in dropdown.options[1:]]))
        with allure.step('Enter city'):
            self.element_is_clickable(self.locators.CITY).send_keys(person.city)

    @allure.step('Save address')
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

    @allure.step('Select random interests')
    def select_random_interests(self):
        interests = [interest.text for interest in self.elements_are_visible(self.locators.INTERESTS_TITLES)]
        interests_to_select = random.choices(interests, k=random.randrange(1, len(interests)+1))
        for item in interests_to_select:
            self.element_is_clickable(self.locators.interests_checkbox(item)).click()

    @allure.step('Save interests')
    def save_interests(self):
        self.element_is_clickable(self.locators.SAVE_INTERESTS_BUTTON).click()

    @allure.step('Reset interests')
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

    @allure.step('Enter account password "{password}"')
    def enter_account_password(self, password):
        self.element_is_clickable(self.locators.ACCOUNT_PASSWORD).send_keys(password)

    @allure.step('Re-enter password "{password}"')
    def enter_account_confirm_password(self, password):
        self.element_is_clickable(self.locators.ACCOUNT_CONFIRM_PASSWORD).send_keys(password)

    @allure.step('Check Terms checkbox')
    def check_agree(self):
        self.element_is_clickable(self.locators.AGREE_CHECKBOX).click()

    @allure.step('Submit')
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

    @allure.step('Submit all forms')
    def submit_all_forms(self):
        self.login()
        self.save_details()
        self.save_address()
        self.save_interests()
        self.submit()

    @property
    def all_alerts(self):
        return [alert.text for alert in self.elements_are_visible(self.locators.ALERTS)]


class DataTablePage(BasePage):

    PAGE_URL = '/data-table'
    locators = DataTablePageLocators()
    
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step('Open the Data Table page')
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
    
    @allure.step('Type "{text}" into search field')
    def table_search(self, text):
        self.element_is_clickable(self.locators.SEARCH).send_keys(text)

    def count_pages(self):
        return len(self.elements_are_visible(self.locators.PAGES))
    
    @allure.step('Go to page {page_num}')
    def go_to_page(self, page_num):
        self.element_is_clickable(self.locators.page(page_num), error_message='No such page').click()

    def page_is_current(self, page_num):
        return self.element_is_visible(self.locators.page(page_num)).get_attribute('aria-current') == 'page'
        
    @allure.step('Click column {column_num} header to sort')
    def sort(self, column_num):
        self.element_is_clickable(self.locators.header(column_num), error_message='Can\'t sort by this column').click()

    def column_sort_type(self, column_num):
        return self.element_is_visible(self.locators.header(column_num)).get_attribute('aria-sort') 

    @allure.step('Click "Edit" in row {row_num}')
    def edit_row(self, row_num):
        self.element_is_clickable(self.locators.edit_button(row_num), error_message='No such row').click()

    @property
    def edit_dialog_is_visible(self):
        try:
            self.element_is_visible(self.locators.EDIT_DIALOG)
            return True
        except TimeoutException:
            return False

    @allure.step('Edit book name with "{new_book_name}"')
    def edit_book_name(self, new_book_name):
        name_input = self.element_is_clickable(self.locators.EDIT_BOOK_NAME)
        name_input.clear()
        name_input.send_keys(new_book_name)

    @allure.step('Save changes')
    def save_changes(self):
        self.element_is_clickable(self.locators.EDIT_BOOK_SAVE).click()

    @allure.step('Click "+ Add book"')
    def add_new_book(self):
        self.element_is_clickable(self.locators.ADD_BOOK_BUTTON).click()

    @property
    def new_book_dialog_is_visible(self):
        try:
            self.element_is_visible(self.locators.NEW_BOOK_DIALOG)
            return True
        except TimeoutException:
            return False

    @allure.step('Fill required fields in new book dialog')
    def fill_new_book_required_fields(self, book):
        with allure.step('Enter book name'):
            self.element_is_clickable(self.locators.NEW_BOOK_NAME).send_keys(book.name)
        with allure.step('Enter book author'):
            self.element_is_clickable(self.locators.NEW_BOOK_AUTHOR).send_keys(book.author)
        with allure.step('Select genre'):
            self.dropdown(self.locators.NEW_BOOK_GENRE).select_by_visible_text(book.genre)

    @allure.step('Save new book')
    def save_new_book(self):
        self.element_is_clickable(self.locators.SAVE_NEW_BOOK).click()

    @allure.step('Delete row {row_num}')
    def delete_row(self, row_num):
        self.element_is_clickable(self.locators.delete_button(row_num), error_message='No such row').click()

    @property
    def delete_dialog_is_visible(self):
        try:
            self.element_is_visible(self.locators.DELETE_DIALOG)
            return True
        except TimeoutException:
            return False

    @allure.step('Confirm delete')
    def confirm_delete(self):
        self.element_is_clickable(self.locators.CONFIRM_DELETE).click()


class AlertsDialogsPage(BasePage):

    # МОЖЕТ БЫТЬ УБРАТЬ ПОВТОРЕНИЯ

    PAGE_URL = '/alerts-dialogs'
    locators = AlertsDialogsPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Open the Alerts & Dialogs page')
    def open(self):
        return super().open(self.PAGE_URL)
 
    @allure.step('Open info dialog')
    def open_info_dialog(self):
        self.element_is_clickable(self.locators.INFO_DIALOG_BUTTON).click()          
        with allure.step('Wait info dialog to appear'):
            return self.element_is_visible(self.locators.INFO_DIALOG, error_message='Info dialog did not appear')
    
    @allure.step('Close info dialog')
    def close_info_dialog(self):
        self.element_is_clickable(self.locators.INFO_DIALOG_CLOSE_BUTTON).click()
        with allure.step('Wait info dialog to disappear'):
            self.element_is_not_visible(self.locators.INFO_DIALOG, error_message= 'Info dialog did not disappear')

    @property
    def info_dialog_title(self):
        return self.element_is_visible(self.locators.INFO_DIALOG_TITLE).text

    @property
    def info_dialog_result_message(self):
        return self.element_is_visible(self.locators.CLOSE_INFO_DIALOG_RESULT).text

    @allure.step('Open confirm dialog')
    def open_confirm_dialog(self):
        self.element_is_clickable(self.locators.CONFIRM_DIALOG_BUTTON).click()
        with allure.step('Wait confirm dialog to appear'):
            return self.element_is_visible(self.locators.CONFIRM_DIALOG, error_message='Confirm dialog did not appear')

    @allure.step('Confirm')
    def click_confirm(self):
        self.element_is_clickable(self.locators.CONFIRM_DIALOG_OK_BUTTON).click()
        with allure.step('Wait confirm dialog to disappear'):
            self.element_is_not_present(self.locators.CONFIRM_DIALOG, error_message='Confirm dialog is still in the DOM')

    @property
    def confirm_dialog_result_message(self):
        return self.element_is_visible(self.locators.CONFIRM_RESULT).text

    @allure.step('Open delete dialog')
    def open_delete_dialog(self):
        self.element_is_clickable(self.locators.DELETE_DIALOG_BUTTON).click()
        with allure.step('Wait delete dialog to appear'):
            return self.element_is_visible(self.locators.DELETE_DIALOG, error_message='Delete dialog did not appear')

    @allure.step('Delete account')
    def click_delete(self):
        self.element_is_clickable(self.locators.DELETE_ACCOUNT_BUTTON).click()
        with allure.step('Wait delete dialog to disappear'):
            self.element_is_not_visible(self.locators.DELETE_DIALOG, error_message = 'Delete dialog did not disappear')

    @property
    def delete_dialog_result_message(self):
        return self.element_is_visible(self.locators.DELETE_RESULT).text

    @allure.step('Open keyboard dialog')
    def open_keyboard_dialog(self):
        self.element_is_clickable(self.locators.KEYBOARD_DIALOG_BUTTON).click()
        with allure.step('Wait keyboard dialog to appear'):
            return self.element_is_visible(self.locators.KEYBOARD_DIALOG, error_message='Keyboard dialog did not appear')

    @allure.step('Press ESCAPE key')
    def push_escape(self):
        self.action.send_keys(Keys.ESCAPE).perform()
        with allure.step('Wait keyboard dialog to disappear'):
            self.element_is_not_visible(self.locators.KEYBOARD_DIALOG, error_message = 'Keyboard dialog did not disappear')

    @property
    def keyboard_dialog_result_message(self):
        return self.element_is_visible(self.locators.ESCAPE_RESULT).text

    @allure.step('Dismiss session expiring notification')
    def open_session_expiring_dialog(self):
        self.element_is_clickable(self.locators.SESSION_EXPIRING_DISMISS_BUTTON).click()
        with allure.step('Wait notification dialog to appear'):
            return self.element_is_visible(self.locators.DISMISS_DIALOG, error_message='Dismiss dialog did not appear')

    @property
    def dismiss_dialog_data_notif_id(self):
        return self.element_is_visible(self.locators.DISMISS_DIALOG).get_attribute('data-notif-id')

    @property
    def dismiss_dialog_title(self):
        return self.element_is_visible(self.locators.DISMISS_DIALOG_TITLE).text

    @allure.step('Confirm')
    def click_dismiss(self):
        self.element_is_clickable(self.locators.DISMISS_BUTTON).click()
        with allure.step('Wait notification dialog to disappear'):
            self.element_is_not_visible(self.locators.DISMISS_DIALOG, error_message='Dismiss dialog did not disappear')

    @property
    def dismiss_dialog_result_message(self):
        return self.element_is_visible(self.locators.DISMISS_RESULT).text


class DatePickerPage(BasePage):

    PAGE_URL = '/date-picker'
    locators = DatePickerPageLocators()
    
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step('Open the Date Picker page')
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

    @allure.step('Type "{date}" into basic date input')
    def enter_basic_date(self, date):
        self.element_is_present(self.locators.BASIC_DATE_INPUT).send_keys(self.format_date(date))

    @property
    def selected_basic_date(self):
        return self.element_is_present(self.locators.BASIC_DATE_INPUT).get_attribute('value')

    @allure.step('Click "Pick a date"')
    def click_pick_a_date(self):
        self.element_is_clickable(self.locators.PICK_A_DATE_BUTTON).click()

    @allure.step('Select date "{date}"')
    def calendar_select_date(self, date):
        date_formatted = datetime.strptime(date, '%Y-%m-%d')
        month_year = date_formatted.strftime('%B %Y')
        direction = self.locators.CALENDAR_PREVIOUS if date_formatted < datetime.now() else self.locators.CALENDAR_NEXT
        with allure.step(f'Navigate to target calendar page "{month_year}"'):
            while self.element_is_visible(self.locators.CALENDAR_HEADER).text != month_year:
                self.element_is_clickable(direction).click()
        with allure.step('Select the date'):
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
    
    @allure.step('Enter Start date "{date}"')    
    def range_select_start_date(self, date):
        self.element_is_clickable(self.locators.RANGE_START_INPUT).send_keys(self.format_date(date))

    @allure.step('Enter End date "{date}"')
    def range_select_end_date(self, date):
        self.element_is_clickable(self.locators.RANGE_END_INPUT).send_keys(self.format_date(date))

    @property
    def range_select_result(self):
        return self.element_is_visible(self.locators.RANGE_RESULT).text

    @allure.step('Enter book appointment date "{date}"')
    def book_appointment_select_date(self, date):
        self.element_is_clickable(self.locators.BOOK_APPOINTMENT_INPUT).send_keys(date)

    @property
    def book_appointment_select_result(self):
        return self.element_is_visible(self.locators.BOOK_APPOINTMENT_RESULT).text


class TabsWindowsPage(BasePage):

    PAGE_URL = '/tabs-windows'
    locators = TabsWindowsPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Open the Tabs & Windows page')
    def open(self):
        return super().open(self.PAGE_URL)

    @allure.step('Open Scenario 1 link')
    def open_scenario1_link(self):
        self.element_is_clickable(self.locators.OPEN_LINK_BUTTON).click()
    
    @allure.step('Open Scenario 3 link and switch to new tab')
    def open_and_switch_to_scenario3_link(self):
        self.click_and_switch_to_new_tab(self.locators.OPEN_AND_RETURN_BUTTON)

    @property
    def return_message(self):
        return self.element_is_visible(self.locators.RETURN_MESSAGE).text
    
    @allure.step('Open Scenario 4 link and switch to new tab')
    def open_and_switch_to_scenario4_link(self):
        self.click_and_switch_to_new_tab(self.locators.OPEN_AND_ASSERT_BUTTON)

    @property
    def scenario4_link_url(self):
        return self.element_is_present(self.locators.OPEN_AND_ASSERT_BUTTON).get_attribute('href')

    @allure.step('Open Scenario 5 link and switch to new tab')
    def open_and_switch_to_scenario5_link(self):
        self.click_and_switch_to_new_tab(self.locators.OPEN_AND_CLOSE_TAB_BUTTON)

    @allure.step('Go to original tab')
    def go_to_original_tab(self):
        original_tab = self.opened_tabs[0]
        self.driver.switch_to.window(original_tab)


class MultiSelectPage(BasePage):

    PAGE_URL = '/multi-select'
    locators = MultiSelectPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Open the Multi Select page')
    def open(self):
        return super().open(self.PAGE_URL)

    @allure.step('Select single option "{option_text}"')
    def scenario1_select_option(self, option_text):
        self.dropdown(self.locators.SCENARIO1_MULTISELECT).select_by_visible_text(option_text)

    @property
    def scenario1_selected_options(self):
        return [option.text for option in self.dropdown(self.locators.SCENARIO1_MULTISELECT).all_selected_options]

    @allure.step('Select multiple options "{option_text_list}"')
    def scenario2_select_options(self, option_text_list):
        for option in option_text_list:
            self.dropdown(self.locators.SCENARIO2_MULTISELECT).select_by_visible_text(option)

    @property
    def scenario2_selected_options(self):
        return [option.text for option in self.dropdown(self.locators.SCENARIO2_MULTISELECT).all_selected_options]

    @allure.step('Click "Pre-select All"')
    def scenario3_preselect_all(self):
        self.element_is_clickable(self.locators.PRESELECT_ALL_BUTTON).click()

    @allure.step('Deselect option "{option_text}"')
    def scenario3_deselect_option(self, option_text):
        self.dropdown(self.locators.SCENARIO3_MULTISELECT).deselect_by_visible_text(option_text)

    @property
    def scenario3_selected_options(self):
        return [option.text for option in self.dropdown(self.locators.SCENARIO3_MULTISELECT).all_selected_options]

    @allure.step('Open Scenario 4 "Select frameworks" multiselect')
    def scenario4_open_multiselect(self):
        self.element_is_clickable(self.locators.SCENARIO4_SELECT_FRAMEWORKS_BUTTON).click()

    @allure.step('Select option "{option_text}"')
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

    @allure.step('Open Scenario 5 "Select frameworks" multiselect')
    def scenario5_open_multiselect(self):
        self.element_is_clickable(self.locators.SCENARIO5_SELECT_FRAMEWORKS_BUTTON).click()

    @property
    def scenario5_options(self):
        return [option.text for option in self.elements_are_visible(self.locators.SCENARIO5_OPTIONS)]

    @allure.step('Click "Select all"')
    def scenario5_select_all(self):
        self.element_is_clickable(self.locators.SCENARIO5_SELECT_ALL_BUTTON).click()

    @allure.step('Click "Clear all"')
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

    @allure.step('Click "{tag_text}" tag\'s close button')
    def scenario6_remove_tag(self, tag_text):
        self.element_is_clickable(self.locators.scenario6_tag_remove_button(tag_text)).click()

    def scenario6_tag_is_present(self, tag_text):
        try:
            self.element_is_visible(self.locators.scenario6_tag(tag_text))
            return True
        except TimeoutException:
            return False

    @allure.step('Type "{text}" into search field')
    def scenario7_search(self, text):
        self.element_is_clickable(self.locators.SCENARIO7_SEARCH).send_keys(text)

    @allure.step('Select all filtered options')    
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


class UploadPage(BasePage):

    PAGE_URL = '/file-upload'
    locators = UploadPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Open the Upload page')
    def open(self):
        return super().open(self.PAGE_URL)
    
    @allure.step('Upload file for Scenario {scenario}')
    def upload_file_for_scenario(self, scenario:int, path: Path):
        try:
            input_locator = self.locators.SCENARIO_INPUTS[scenario]
        except KeyError:
            raise ValueError(f'File upload is not defined for scenario {scenario}')
        self.element_is_present(input_locator).send_keys(str(path))
        return path.name

    @property
    def scenario1_upload_result(self):
        return self.element_is_visible(self.locators.SCENARIO1_UPLOAD_RESULT).text

    @allure.step('Upload multiple files')
    def scenario2_upload_multiple_files(self, test_files_folder: Path):
        files = list(test_files_folder.iterdir())
        file_paths = '\n'.join(str(file) for file in files)
        file_names = [file.name for file in files]

        self.element_is_present(self.locators.SCENARIO2_INPUT).send_keys(file_paths)
        return file_names

    @property
    def scenario2_upload_result(self):
        result_text = self.element_is_visible(self.locators.SCENARIO2_UPLOAD_RESULT).text
        try:    
            return result_text, int(result_text.split()[0])
        except (ValueError, IndexError):
            raise ValueError('Couldn\'t find upload count in result text')
    
    @property
    def scenario3_status(self):
        return self.element_is_visible(self.locators.SCENARIO3_STATUS).text
    
    @property
    def scenario4_drop_zone_text(self):
        return self.element_is_visible(self.locators.SCENARIO4_DROPZONE).text
    
    @property
    def scenario5_error_message(self):
        try:
            return self.element_is_visible(self.locators.SCENARIO5_ERROR).text
        except TimeoutException:
            return None
    
    @property
    def scenario6_success_message(self):
        try:
            return self.element_is_visible(self.locators.SCENARIO6_SUCCESS).text
        except TimeoutException:
            return None
    
    @property
    def scenario6_error_message(self):
        try:
            return self.element_is_visible(self.locators.SCENARIO6_ERROR).text
        except TimeoutException:
            return None
    
    @property
    def scenario7_uploaded_files(self):
        return self.element_is_visible(self.locators.SCENARIO7_RESULT).text
    
    @allure.step('Click upload')
    def scenario8_click_upload(self):
        self.element_is_clickable(self.locators.SCENARIO8_UPLOAD_BUTTON).click()

    @allure.step('Wait progress to be 100')
    def scenario8_wait_progress_to_be_100(self):
        return self.wait_for_element_attribute_value('aria-valuenow', '100', self.locators.SCENARIO8_PROGRESS_BAR, 15)

    @property
    def scenario8_progress_bar_is_visible(self):
        try:
            self.element_is_visible(self.locators.SCENARIO8_PROGRESS_BAR)
            return True
        except TimeoutException:
            return False

 
class IFramesPage(BasePage):

    PAGE_URL = '/iframes'
    locators = IFramesPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Open the IFrames page')
    def open(self):
        return super().open(self.PAGE_URL)

    @allure.step('Go to Basic iframe')
    def go_to_basic_iframe(self):
        self.switch_to_iframe(self.locators.BASIC_IFRAME)

    @allure.step('Enter name "{name}"')
    def enter_name(self, name):
        name_input = self.element_is_clickable(self.locators.NAME_INPUT)
        name_input.click()
        name_input.send_keys(name)

    @allure.step('Submit')
    def submit_name(self):
        self.element_is_clickable(self.locators.SUBMIT_NAME_BUTTON).click()

    @property
    def submit_result_message(self):
        return self.wait_for_element_text(self.locators.SUBMIT_NAME_RESULT, 5)

    @allure.step('Go to Language preferences iframe')
    def go_to_language_prefs_iframe(self):
        self.switch_to_iframe(self.locators.LANGUAGE_PREFS_IFRAME)

    @allure.step('Select language "{option}"')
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

    @allure.step('Agree to terms')
    def agree_to_terms(self):
        self.element_is_clickable(self.locators.AGREE_CHECKBOX).click()

    @property
    def agreed(self):
        return self.element_is_visible(self.locators.AGREE_CHECKBOX).is_selected()

    @allure.step('Save preferences')
    def save_prefs(self):
        self.element_is_clickable(self.locators.SAVE_PREFS_BUTTON).click()

    @property
    def save_prefs_result_message(self):
        return self.wait_for_element_text(self.locators.SAVE_PREFS_RESULT, 5)

    @allure.step('Go to iframe {num}')
    def go_to_multi_iframe(self, num):
        self.switch_to_iframe(self.locators.MULTI_IFRAMES[num])

    @property
    def multi_iframe_title(self):
        return self.element_is_visible(self.locators.MULTI_IFRAME_TITLE).text.lower()

    @allure.step('Click button')
    def click_button_in_multi_iframe(self):
        self.element_is_clickable(self.locators.MULTI_BUTTON).click()

    @property
    def multi_iframe_result_message(self):
        return self.wait_for_element_text(self.locators.MULTI_RESULT, 5).lower()
        
    @allure.step('Go to Nested iframe')
    def open_nested_iframe(self):
        with allure.step('Switch to outer iframe'):
            self.switch_to_iframe(self.locators.OUTER_IFRAME)
        with allure.step('Switch to inner iframe'):
            self.switch_to_iframe(self.locators.INNER_IFRAME)
        
    @allure.step('Enter secret code "{secret_code}"')
    def enter_secret_code(self, secret_code):
        code_input = self.element_is_clickable(self.locators.SECRET_CODE_INPUT)
        code_input.click()
        code_input.send_keys(secret_code)

    @allure.step('Unlock')    
    def unlock(self):
        self.element_is_clickable(self.locators.UNLOCK_BUTTON).click()
        
    @property
    def nested_iframe_result(self):
        return self.wait_for_element_text(self.locators.NESTED_FRAME_RESULT, 5)
        
    @allure.step('Go to Dynamic content iframe')
    def open_dynamic_iframe(self):
        self.switch_to_iframe(self.locators.DYNAMIC_CONTENT_IFRAME)
        
    @allure.step('Wait for dynamic content')
    def wait_for_dynamic_content(self):
        self.element_is_visible(self.locators.REVEAL_SECRET_BUTTON)
        
    @allure.step('Enter reveal code "{reveal_code}"')
    def enter_reveal_code(self, reveal_code):
        code_input = self.element_is_clickable(self.locators.REVEAL_CODE_INPUT)
        code_input.click()
        code_input.send_keys(reveal_code)

    @allure.step('Reveal secret')
    def reveal_secret(self):
        self.element_is_clickable(self.locators.REVEAL_SECRET_BUTTON).click()
        
    @property
    def dynamic_iframe_result(self):
        return self.wait_for_element_text(self.locators.DYNAMIC_CONTENT_IFRAME_RESULT, 5)
        
    @allure.step('Go to Form validation iframe')
    def open_validation_iframe(self):
        self.switch_to_iframe(self.locators.VALIDATION_IFRAME)
        
    @allure.step('Register')    
    def register(self):
        self.element_is_clickable(self.locators.REGISTER_BUTTON).click()
        
    @property
    def errors(self):
        return [error.text for error in self.elements_are_visible(self.locators.ERRORS)]


