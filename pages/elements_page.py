from selenium.common import TimeoutException
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from components.table import Table
from locators.elements_locators import AlertsDialogsPageLocators, FormsPageLocators, RadioPageLocators, MultiSelectLocators, TabsWindowsPageLocators, WebTablePageLocators, ButtonsPageLocators, LinksPageLocators, UploadPageLocators, DynamicWaitsPageLocators
from selenium.webdriver.support.color import Color
import requests
import random
from pathlib import Path


class FormsPage(BasePage):

    PAGE_URL = '/forms'
    locators = FormsPageLocators()

    def __init__(self, driver):
        super().__init__(driver)
    
    def open(self):
        return super().open(self.PAGE_URL)

    def submit(self):
        self.element_is_clickable(self.locators.SUBMIT_BUTTON).click()

    def choose_country(self, country_name:str = None):
        """Select a country from the Country dropdown.

        If no country is provided, or the provided country does not exist,
        a random country will be selected instead.

        Args:
            country_name (str | None): Country name in English.
        """
        dropdown = self.dropdown(self.locators.COUNTRY)
        country_name = country_name.lower() if country_name else None
        # The demo site does not select the already
        # selected default option (India).
        all_options = [option.get_attribute('value') for option in dropdown.options if option.get_attribute('value') != 'india']

        if country_name in all_options:
            dropdown.select_by_value(country_name)
        else:
            dropdown.select_by_value(random.choice(all_options))


    def choose_interests(self, person):
        for interest in person.interests:
            self.element_is_visible(self.locators.interests_checkbox(interest)).click()

    def fill_all_required_fields(self, person):
        self.element_is_visible(self.locators.FIRST_NAME).send_keys(person.first_name)
        self.element_is_visible(self.locators.LAST_NAME).send_keys(person.last_name)
        self.element_is_visible(self.locators.EMAIL).send_keys(person.email)
        self.element_is_visible(self.locators.PHONE).send_keys(person.phone)
        self.element_is_visible(self.locators.DATE_OF_BIRTH).send_keys(person.date_of_birth)
        self.element_is_visible(self.locators.gender_radiobutton(person.gender)).click()
        self.choose_country(person.country)
        self.element_is_visible(self.locators.CITY).send_keys(person.city)
        self.element_is_visible(self.locators.PASSWORD).send_keys(person.password)
        self.element_is_visible(self.locators.CONFIRM_PASSWORD).send_keys(person.password)
        self.element_is_visible(self.locators.AGREE_CHECKBOX).click()

    def fill_not_required_fields(self, person):
        self.element_is_visible(self.locators.ABOUT_YOU).send_keys(person.bio)
        self.choose_interests(person)

    def fill_all_fields(self, person):
        self.fill_all_required_fields(person)
        self.fill_not_required_fields(person)

    @property
    def success_message(self):
        return self.element_is_present(self.locators.SUCCESS_MESSAGE)


class MultiSelectPage(BasePage):

    PAGE_URL = '/multi-select'
    locators = MultiSelectLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)
    
    def select_random_frameworks(self):
        item_list = self.elements_are_visible(self.locators.ALL_FRAMEWORKS_LIST)
        items_to_select = random.sample(item_list, random.randint(1, len(item_list)))
        for item in items_to_select:
            self.scroll_to_element(item)
            item.click()

    def get_selected_frameworks(self):
        item_list = self.elements_are_visible(self.locators.ALL_FRAMEWORKS_LIST)
        selected_frameworks = {item.get_attribute('value') for item in item_list if item.is_selected()}
        return selected_frameworks

    @property
    def selected_frameworks_output(self):
        return set(self.element_is_visible(self.locators.SELECTED_OUTPUT).text.split(', '))
    

class RadioPage(BasePage):

    PAGE_URL = '/radio-checkbox'
    locators = RadioPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)

    def click_radiobutton(self, scenario, option):
        self.element_is_visible(self.locators.radiobutton(scenario, option)).click()

    def click_checkbox(self, scenario):
        self.element_is_visible(self.locators.checkbox(scenario)).click()

    def all_scenario_radiobuttons(self, scenario):
        return self.elements_are_present(self.locators.all_scenario_radios(scenario))
    
    def selected_radiobuttons(self, scenario):
        radiobuttons = self.all_scenario_radiobuttons(scenario)
        selected = [option.get_attribute('value')
                    for option in radiobuttons
                    if option.is_selected()]
        return selected
    
    def selected_option(self, scenario):
        selected = self.selected_radiobuttons(scenario)
        if len(selected) > 1:
            raise AssertionError('More than one radiobuttons selected')
        return selected[0] if selected else None
   

class WebTablePage(BasePage):

    locators = WebTablePageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return self.driver.get('https://letcode.in/table/')
    
    def get_table(self, table_num):
        tables = self.locators.TABLES
        if table_num in tables.keys():
            return Table(self.element_is_present(tables[table_num]))
        raise IndexError(f"There's no table №{table_num}")

    def click_header_to_sort(self, col_num):
        header = self.element_is_present(self.locators.TABLE_SORTABLE).find_elements(*self.locators.HEADERS)[col_num-1]
        self.element_is_clickable(header).click()

    def get_checkbox_in_cell(self, cell):
        return self.element_is_clickable(cell.find_element(*self.locators.CHECKBOX))



        

    



        





    # посчитать столбцы !
    # посчитать строки !
    # получить хэдеры !
    # получить содержимое клетки
    # получить номер строки по содержимому
    # по заголовку получить все значения в таблице



    # получить все цены и проверить сумму:
        # посчитать строки
        # по заголовку получить все цены
        # получить сумму из футера
        # сложить все цены 
        # проверить, что сумма совпадает со значением в таблице

    # по имени получить строку и проставить в другом столбце галочку    
        # найти номер строки с именем радж
        # получить клетку с чекбоксом
        # кликнуть чекбокс
        # проверить, что он кликнут

    
    # проверить сортировку каждой колонки
        # получить список хэдеров
        # пройтись по каждому хэдеру и получить список значений
        # кликнуть на хэдер
        # снова получить списки значений
        # отсортировать и сравнить списки


class ButtonsPage(BasePage):

    locators = ButtonsPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return self.driver.get('https://letcode.in/button/')
    
    def click_home_button(self):
        return self.element_is_clickable(self.locators.HOME_BUTTON).click()

    @property
    def location_button_x_and_y(self):
        return self.element_is_present(self.locators.LOCATION_BUTTON).location

    @property
    def color_button_rgb(self):
        rgba = self.element_is_present(self.locators.COLOR_BUTTON).value_of_css_property('background-color')
        return Color.from_string(rgba).rgb

    @property
    def tall_fat_button_size(self):
        button = self.element_is_present(self.locators.SIZE_BUTTON)
        return button.size

    @property
    def disabled_button_is_disabled(self):
        return self.element_is_present(self.locators.DISABLED_BUTTON)

    def click_and_hold_button(self):
        button = self.element_is_present(self.locators.HOLD_BUTTON)
        self.action.move_to_element(button).click_and_hold().pause(2).release().perform()

    @property
    def hold_button_text(self):
        text_element = self.element_is_present(self.locators.HOLD_BUTTON).find_element(*self.locators.HOLD_TEXT)
        return text_element.text
    

class LinksPage(BasePage):

    PAGE_URL = '/links'
    locators = LinksPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)
    
    def open_selenium_course_link(self) -> str:
        selenium_course_link = self.element_is_present(self.locators.SELENIUM_COURSE_LINK)
        link_href = selenium_course_link.get_attribute('href')
        self.click_and_switch_to_new_tab(selenium_course_link)
        return link_href
    
    def click_status_code_button(self, status_code):
        button = self.element_is_clickable(self.locators.status_code_button(status_code))
        button.click()
        return button
    
    @property
    def status_message(self):
        message = self.element_is_visible(self.locators.API_STATUS_CODE).text.strip(')').replace('Status Code: ', '').split(' (')
        status = {
            'code': message[0],
            'text': message[1]
        }
        return status
        
    def get_broken_link_status_code(self):
        link = self.element_is_present(self.locators.BROKEN_LINK)
        link_href = link.get_attribute('href')
        
        return requests.get(link_href).status_code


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
        return self.element_contents_text('5', self.locators.COUNTER, error_message='Counter did not reach 5')
    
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