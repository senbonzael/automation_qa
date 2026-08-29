from selenium.common import TimeoutException
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from locators.intermediate_elements_locators import AlertsDialogsPageLocators, DataTablePageLocators, DatePickerPageLocators, FormsPageLocators, IFramesPageLocators, MultiSelectPageLocators, TabsWindowsPageLocators, UploadPageLocators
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


class MultiSelectPage(BasePage):

    PAGE_URL = '/multi-select'
    locators = MultiSelectPageLocators()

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


class UploadPage(BasePage):

    PAGE_URL = '/file-upload'
    locators = UploadPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)
    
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
    
    def scenario8_click_upload(self):
        self.element_is_clickable(self.locators.SCENARIO8_UPLOAD_BUTTON).click()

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


