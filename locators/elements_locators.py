from selenium.webdriver.common.by import By

class FormsPageLocators:

    # Required fields
    FIRST_NAME = (By.CSS_SELECTOR, '[data-testid="input-first-name"]')
    LAST_NAME = (By.CSS_SELECTOR, '[data-testid="input-last-name"]')
    EMAIL = (By.CSS_SELECTOR, '[data-testid="input-email"]')
    PHONE = (By.CSS_SELECTOR, '[data-testid="input-phone"]')
    DATE_OF_BIRTH = (By.CSS_SELECTOR, '[data-testid="input-dob"]')
    
    @staticmethod
    def gender_radiobutton(gender_name:str):
        """
        Returns:
            tuple: Selenium locator for the gender radio button
        """
        return (By.CSS_SELECTOR, f'[data-testid="radio-gender-{gender_name.lower()}"]')
    
    COUNTRY = (By.CSS_SELECTOR, 'select')
    CITY = (By.CSS_SELECTOR, '[data-testid="input-city"]')
    
    PASSWORD = (By.CSS_SELECTOR, '[data-testid="input-password"]')
    CONFIRM_PASSWORD = (By.CSS_SELECTOR, '[data-testid="input-confirm-password"]')
    AGREE_CHECKBOX = (By.CSS_SELECTOR, '[data-testid="checkbox-terms"]')

    # Bio
    ABOUT_YOU = (By.CSS_SELECTOR, '[data-testid="textarea-bio"]')
    
    @staticmethod
    def interests_checkbox(checkbox_name:str):
        """
        Returns:
            tuple: Selenium locator for the interest checkbox
        """
        return (By.CSS_SELECTOR, f'[data-testid="checkbox-interest-{checkbox_name.lower()}"]')

    # Buttons    
    SUBMIT_BUTTON = (By.CSS_SELECTOR, '[data-testid="submit-form-btn"]')
    RESET_BUTTON = (By.CSS_SELECTOR, '[data-testid="reset-form-btn"]')

    # Success
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, '[data-testid="form-success-msg"]')
    SUCCESS_MESSAGE_CONTENT = (By.CSS_SELECTOR, '[data-testid="form-success-msg"] #submittedName')

    # Error messages  
    FIRST_NAME_ERROR = (By.CSS_SELECTOR, '[data-testid="error-first-name"]')
    LAST_NAME_ERROR = (By.CSS_SELECTOR, '[data-testid="error-last-name"]')
    EMAIL_ERROR = (By.CSS_SELECTOR, '[data-testid="error-email"]')
    PHONE_ERROR = (By.CSS_SELECTOR, '[data-testid="error-phone"]')
    DATE_OF_BIRTH_ERROR = (By.CSS_SELECTOR, '[data-testid="error-dob"]')
    GENDER_ERROR = (By.CSS_SELECTOR, '[data-testid="error-gender"]')

    COUNTRY_ERROR = (By.CSS_SELECTOR, '[data-testid="error-country"]')
    CITY_ERROR = (By.CSS_SELECTOR, '[data-testid="error-city"]')

    PASSWORD_ERROR = (By.CSS_SELECTOR, '[data-testid="error-password"]')
    CONFIRM_PASSWORD_ERROR = (By.CSS_SELECTOR, '[data-testid="error-confirm-password"]')
    AGREE_CHECKBOX_ERROR = (By.CSS_SELECTOR, '[data-testid="error-terms"]')


class MultiSelectLocators:

    # Senario 4
    ALL_FRAMEWORKS_LIST = (By.CSS_SELECTOR, '[data-testid="tech-checkbox-group"] input')
    SELECTED_OUTPUT = (By.CSS_SELECTOR, '[data-testid="tech-selected-output"] span')


class RadioPageLocators:

    
    @staticmethod
    def checkbox(scenario):
        if scenario in (6, 7):
            return (By.CSS_SELECTOR, f'[data-testid="checkbox-{'remember-me' if scenario==6 else 'terms'}"]')
        raise ValueError(f"Scenario {scenario} does not contain checkbox")

    @staticmethod
    def radiobutton(scenario, value:str):
        value = value.replace(' ','-').lower()

        if scenario in (1, 2):
            return (By.CSS_SELECTOR, f'[data-testid="radio-{value}-{scenario}"]')
        if scenario == 3:
            return (By.CSS_SELECTOR, f'[data-testid="radio-bug-{value}"]')
        if scenario in (4, 5):
            return (By.CSS_SELECTOR, f'[data-testid="radio-{value}"]')
        raise ValueError(f"Scenario {scenario} does not contain radiobuttons")
            
    @staticmethod
    def all_scenario_radios(scenario):
        if scenario in range(1, 6):
            return (By.XPATH, f"(//*[@class = 'space-y-2'])[{scenario}]//input")
        raise ValueError(f"Scenario {scenario} does not contain radiobuttons")


class WebTablePageLocators:

    TABLE_SHOPPING = (By.ID, 'shopping')
    TABLE_HANDLE = (By.ID, 'simpletable')
    TABLE_SORTABLE = (By.XPATH, '(//table)[3]')

    TABLES = {
        1:TABLE_SHOPPING,
        2:TABLE_HANDLE,
        3:TABLE_SORTABLE,
    }

    HEADERS = (By.XPATH, './/thead//th')
    ROWS = (By.XPATH, './/tbody//tr')
    CELLS = (By.XPATH, './/td')
    FOOTERS = (By.XPATH, './/tfoot//td')

    CHECKBOX = (By.XPATH, './/input')


class ButtonsPageLocators:

    HOME_BUTTON = (By.ID, 'home')
    LOCATION_BUTTON = (By.ID, 'position')
    COLOR_BUTTON = (By.ID, 'color')
    SIZE_BUTTON = (By.ID, 'property')
    DISABLED_BUTTON = (By.CSS_SELECTOR, 'button[title="Disabled button"]')
    HOLD_BUTTON = (By.XPATH, '//h2/ancestor::button')
    HOLD_TEXT = (By.XPATH, './/h2')


class LinksPageLocators:

    # scenario 2
    SELENIUM_COURSE_LINK = (By.CSS_SELECTOR, '[data-testid="link-external-course"]')

    # scenario 3
    BROKEN_LINK = (By.CSS_SELECTOR, '[data-testid="link-broken-same"]')

    # scenario 7 
    @staticmethod
    def status_code_button(status_code):
        return (By.XPATH, f'//button[contains(text(),{status_code})]')

    API_STATUS_CODE = (By.CSS_SELECTOR, '[data-testid="result-s07"]')


class UploadPageLocators:

    # scenario 1
    SINGLE_FILE_UPLOAD = (By.CSS_SELECTOR, '[data-testid="fu-single-input"]')
    SINGLE_FILE_UPLOAD_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s01"]')

    # scenario 2
    MULTIPLE_FILES_UPLOAD = (By.CSS_SELECTOR, '[data-testid="fu-multi-input"]')
    MULTIPLE_FILES_UPLOAD_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s02"]')


class DynamicWaitsPageLocators:

    # S01
    DELAYED_ELEMENT = (By.CSS_SELECTOR, '[data-testid="dw-delayed-result"]')
    TRIGGER_DELAY_BUTTON = (By.CSS_SELECTOR, '[data-testid="dw-trigger-delayed"]')

    # S02
    TRIGGER_SPINNER_BUTTON = (By.CSS_SELECTOR, '[data-testid="dw-trigger-spinner"]')
    SPINNER = (By.CSS_SELECTOR, '[data-testid="dw-spinner"]')
    SPINNER_LOAD_SUCCESS = (By.CSS_SELECTOR, '[data-testid="dw-spinner-content"]')

    # S03
    SUCCESS_TOAST_BUTTON = (By.CSS_SELECTOR, '[data-testid="dw-trigger-toast"]')
    ERROR_TOAST_BUTTON = (By.CSS_SELECTOR, '[data-testid="dw-trigger-toast-error"]')
    TOAST_MESSAGE = (By.CSS_SELECTOR, '[data-testid="dw-toast"]')

    # S04
    START_COUNTER_BUTTON = (By.CSS_SELECTOR, '[data-testid="dw-trigger-poll"]')
    COUNTER = (By.CSS_SELECTOR, '[data-testid="dw-poll-count"]')

    # S05
    ARM_BUTTON = (By.CSS_SELECTOR, '[data-testid="dw-arm-enable"]')
    SUBMIT_BUTTON = (By.CSS_SELECTOR, '[data-testid="dw-submit-btn"]')
    SUBMIT_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s05"]')


class TabsWindowsPageLocators:

    # S01
    OPEN_LINK_BUTTON = (By.CSS_SELECTOR, '[data-testid="tw-open-new-tab"]')
    
    # S03
    OPEN_AND_RETURN_BUTTON = (By.CSS_SELECTOR, '[data-testid="tw-open-and-return"]')
    RETURN_MESSAGE = (By.CSS_SELECTOR, '[data-testid="result-s03"]')

    # S04
    OPEN_AND_ASSERT_BUTTON = (By.CSS_SELECTOR, '[data-testid="tw-assert-tab-btn"]')

    # S05
    OPEN_AND_CLOSE_TAB_BUTTON = (By.CSS_SELECTOR, '[data-testid="tw-close-tab-btn"]')


class AlertsDialogsPageLocators:

    # S01
    INFO_DIALOG_BUTTON = (By.CSS_SELECTOR, '[data-testid="open-info-dialog"]')
    INFO_DIALOG = (By.CSS_SELECTOR, '[data-testid="info-alert-dialog"][role="dialog"][aria-modal="true"]') 
    
    INFO_DIALOG_TITLE = (By.ID, 'info-dialog-title')
    INFO_DIALOG_CLOSE_BUTTON = (By.CSS_SELECTOR, '[data-testid="info-dialog-close-btn"]')

    CLOSE_INFO_DIALOG_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s01"]')

    # S02
    CONFIRM_DIALOG_BUTTON = (By.CSS_SELECTOR, '[data-testid="open-confirm-dialog"]')
    CONFIRM_DIALOG = (By.CSS_SELECTOR, '[data-testid="confirm-action-dialog"]')

    CONFIRM_DIALOG_OK_BUTTON = (By.CSS_SELECTOR, '[data-testid="confirm-ok-btn"]')

    CONFIRM_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s02"]')

    # S04
    DELETE_DIALOG_BUTTON = (By.CSS_SELECTOR, '[data-testid="open-delete-dialog"]')
    DELETE_DIALOG = (By.CSS_SELECTOR, '[data-testid="delete-account-dialog"]')

    DELETE_ACCOUNT_BUTTON = (By.CSS_SELECTOR, 'button[aria-label="Confirm account deletion"]')

    DELETE_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s04"]')

    # S06
    KEYBOARD_DIALOG_BUTTON = (By.CSS_SELECTOR, '[data-testid="open-escape-dialog"]')
    KEYBOARD_DIALOG = (By.CSS_SELECTOR, '[data-testid="escape-dismiss-dialog"]')
    ESCAPE_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s06"]')

    # S08
    LOW_SPACE_DISMISS_BUTTON = (By.CSS_SELECTOR, '[data-notif-id="notif-1"] [data-testid="notif-dismiss-btn"]')
    SESSION_EXPIRING_DISMISS_BUTTON = (By.CSS_SELECTOR, '[data-notif-id="notif-2"] [data-testid="notif-dismiss-btn"]')
    SECURITY_ALERT_DISMISS_BUTTON = (By.CSS_SELECTOR, '[data-notif-id="notif-3"] [data-testid="notif-dismiss-btn"]')

    DISMISS_DIALOG = (By.CSS_SELECTOR, '[data-testid="dismiss-confirm-dialog"]')
    DISMISS_DIALOG_TITLE = (By.ID, 'dismiss-dialog-title')
    DISMISS_BUTTON = (By.XPATH, '//div[@data-testid="dismiss-confirm-dialog"]//button[text()="Dismiss"]')
    
    DISMISS_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s08"]')
