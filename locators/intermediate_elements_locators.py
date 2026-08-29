from selenium.webdriver.common.by import By


class FormsPageLocators:

    # F01
    EMAIL = (By.CSS_SELECTOR, '[data-testid="input-login-email"]')
    EMAIL_ERROR = (By.CSS_SELECTOR, '[data-testid="error-login-email"]')
    PASSWORD = (By.ID, 'login-password')
    LOGIN_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-login-submit"]')
    LOGIN_SUCCESS = (By.CSS_SELECTOR, '[data-testid="result-login"]')
    LOGIN_RESET = (By.CSS_SELECTOR, '[data-testid="btn-login-reset"]')

    # F02
    FIRST_NAME = (By.CSS_SELECTOR, '[data-testid="input-first-name"]')
    LAST_NAME = (By.CSS_SELECTOR, '[data-testid="input-last-name"]')
    PHONE = (By.CSS_SELECTOR, '[data-testid="input-phone"]')
    PHONE_ERROR =(By.CSS_SELECTOR, '[data-testid="error-phone"]')
    DATE_OF_BIRTH = (By.CSS_SELECTOR, '[data-testid="input-dob"]')
    GENDER_RADIOS = (By.CSS_SELECTOR, '[data-testid="radio-group-gender"] [name="gender"]')
    SAVE_DETAILS_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-personal-submit"]')
    DETAILS_SUCCESS = (By.CSS_SELECTOR, '[data-testid="result-personal"]')

    # F03
    COUNTRY = (By.CSS_SELECTOR, '[data-testid="select-country"]')
    CITY = (By.CSS_SELECTOR, '[data-testid="input-city"]')
    SAVE_ADDRESS_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-address-submit"]')
    ADDRESS_SUCCESS = (By.CSS_SELECTOR, '[data-testid="result-address"]')

    # F04
    INTERESTS_TITLES = (By.CSS_SELECTOR, '[data-testid="checkbox-group-interests"] label')
    @staticmethod
    def interests_checkbox(checkbox_title:str):
        """
        Returns:
            tuple: Selenium locator for the interest checkbox
        """
        return (By.CSS_SELECTOR, f'[data-testid="checkbox-interest-{checkbox_title.lower()}"]')

    SAVE_INTERESTS_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-interests-submit"]')
    INTERESTS_SUCCESS = (By.CSS_SELECTOR, '[data-testid="result-interests"]')
    INTERESTS_RESET = (By.CSS_SELECTOR, '[data-testid="btn-interests-reset"]')

    # F05
    ACCOUNT_PASSWORD = (By.CSS_SELECTOR, '[data-testid="input-password"]')
    ACCOUNT_PASSWORD_ERROR = (By.CSS_SELECTOR, '[data-testid="error-password"]')
    ACCOUNT_CONFIRM_PASSWORD = (By.CSS_SELECTOR, '[data-testid="input-confirm-password"]')
    ACCOUNT_CONFIRM_PASSWORD_ERROR = (By.CSS_SELECTOR, '[data-testid="error-confirm-password"]')
    AGREE_CHECKBOX = (By.CSS_SELECTOR, '[data-testid="checkbox-terms"]')
    SUBMIT_BUTTON = (By.CSS_SELECTOR, '[data-testid="submit-form-btn"]')
    ACCOUNT_SETUP_SUBMITTED = (By.CSS_SELECTOR, '[data-testid="submitted-name"]')

    ALERTS = (By.CSS_SELECTOR, 'span[role="alert"]')


class DataTablePageLocators:

    HEADERS = (By.CSS_SELECTOR, '[data-testid="table-head"] th')
    ROWS = (By.CSS_SELECTOR, '[data-testid="book-row"]') 
    PAGES = (By.CSS_SELECTOR, '[data-testid^="pagination-page"]')
    @staticmethod
    def cell(row_num, column_num):
        return (By.XPATH, f'((//tbody[@data-testid="table-body"]//tr)[{row_num}]//td)[{column_num}]')
    @staticmethod
    def column(column_num):
        return (By.XPATH, f'//tbody[@data-testid="table-body"]//td[{column_num}]')
    @staticmethod
    def row(row_num):
        return (By.XPATH, f'//tbody[@data-testid="table-body"]//tr[{row_num}]')
    @staticmethod
    def header(column_num):
        return (By.XPATH, f'//thead[@data-testid="table-head"]//th[{column_num}]')
    @staticmethod
    def page(page_num):
        return (By.CSS_SELECTOR, f'[data-testid="pagination-page-{page_num}"]')
    BOOKS_COUNT = (By.CSS_SELECTOR, '[data-testid="row-count"]')
    SEARCH = (By.CSS_SELECTOR, '[data-testid="table-search"]')


    ADD_BOOK_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-add-book"]')
    NEW_BOOK_DIALOG = (By.CSS_SELECTOR, '[data-testid="add-book-dialog"]')
    NEW_BOOK_NAME = (By.CSS_SELECTOR, '[data-testid="add-input-book-name"]')
    NEW_BOOK_AUTHOR = (By.CSS_SELECTOR, '[data-testid="add-input-book-author"]')
    NEW_BOOK_GENRE = (By.CSS_SELECTOR, '[data-testid="add-select-genre"]')
    SAVE_NEW_BOOK = (By.CSS_SELECTOR, '[data-testid="add-dialog-save"]')


    @staticmethod
    def edit_button(row_num):
        return (By.XPATH, f'//tbody[@data-testid="table-body"]//tr[{row_num}]//button[@data-testid="btn-edit-book"]')
    EDIT_DIALOG = (By.CSS_SELECTOR, '[data-testid="edit-book-dialog"]')
    EDIT_BOOK_NAME = (By.CSS_SELECTOR, '[data-testid="edit-input-book-name"]')
    EDIT_BOOK_SAVE = (By.CSS_SELECTOR, '[data-testid="edit-dialog-save"]')


    @staticmethod
    def delete_button(row_num):
        return (By.XPATH, f'//tbody[@data-testid="table-body"]//tr[{row_num}]//button[text()="Delete"]')
    DELETE_DIALOG = (By.CSS_SELECTOR, '[data-testid="delete-book-dialog"]')
    CONFIRM_DELETE = (By.XPATH, '//div[@data-testid="delete-book-dialog"]//button[text()="Delete"]')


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


class DatePickerPageLocators:

    # S01
    BASIC_DATE_INPUT = (By.CSS_SELECTOR, '[data-testid="dp-basic-input"]')

    # S02
    PICK_A_DATE_BUTTON = (By.CSS_SELECTOR, '[data-testid="dp-calendar-trigger"]')
    CALENDAR_PANEL = (By.CSS_SELECTOR, '[data-testid="dp-calendar-panel"]')
    CALENDAR_HEADER = (By.CSS_SELECTOR, '[data-testid="dp-calendar-month-heading"]')
    CALENDAR_PREVIOUS = (By.CSS_SELECTOR, '[data-testid="dp-prev-month"]')
    CALENDAR_NEXT = (By.CSS_SELECTOR, '[data-testid="dp-next-month"]')
    @staticmethod
    def calendar_date(date:str):
        """
        Args:
            date (str): 'YYYY-MM-DD' format

        Returns:
            tuple: locator for date button in calendar
        """
        return (By.CSS_SELECTOR, f'button[data-testid="dp-day-btn"][data-date="{date}"]')
    CALENDAR_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s02"]')

    # S04
    RANGE_START_INPUT = (By.CSS_SELECTOR, '[data-testid="dp-range-start"]')
    RANGE_END_INPUT = (By.CSS_SELECTOR, '[data-testid="dp-range-end"]')
    RANGE_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s04"]')

    # S05
    BOOK_APPOINTMENT_INPUT = (By.CSS_SELECTOR, '[data-testid="dp-constrained-input"]')
    BOOK_APPOINTMENT_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s05"]')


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


class MultiSelectPageLocators:

    SCENARIO1_MULTISELECT = (By.CSS_SELECTOR, '[data-testid="scenario-ms-single"] [data-testid="ms-native-select"]')

    SCENARIO2_MULTISELECT = (By.CSS_SELECTOR, '[data-testid="scenario-ms-multi"] [data-testid="ms-native-select"]')

    SCENARIO3_MULTISELECT = (By.CSS_SELECTOR, '[data-testid="scenario-ms-deselect"] [data-testid="ms-native-select"]')
    PRESELECT_ALL_BUTTON = (By.CSS_SELECTOR, '[data-testid="ms-deselect-trigger"]')
    
    SCENARIO4_SELECT_FRAMEWORKS_BUTTON = (By.CSS_SELECTOR, '[data-testid="scenario-ms-custom"] [data-testid="ms-custom-trigger"]')
    SCENARIO4_SELECT_PANEL = (By.CSS_SELECTOR, '[data-testid="scenario-ms-custom"] [data-testid="ms-custom-panel"]')
    @staticmethod
    def scenario4_option(option_name):
        return (By.XPATH, f'//div[@data-testid="ms-custom-panel"]//div[text()="{option_name}"]')

    SCENARIO5_SELECT_FRAMEWORKS_BUTTON = (By.CSS_SELECTOR, '[data-testid="scenario-ms-select-all"] [data-testid="ms-custom-trigger"]')
    SCENARIO5_SELECT_PANEL = (By.CSS_SELECTOR, '[data-testid="scenario-ms-select-all"] [data-testid="ms-custom-panel"]')
    SCENARIO5_SELECT_ALL_BUTTON = (By.CSS_SELECTOR, '[data-testid="ms-select-all-btn"]')
    SCENARIO5_CLEAR_ALL_BUTTON = (By.CSS_SELECTOR, '[data-testid="ms-clear-all-btn"]')
    SCENARIO5_OPTIONS = (By.CSS_SELECTOR, '[data-testid="scenario-ms-select-all"] [data-testid="ms-custom-option"]')
    
    @staticmethod
    def scenario6_tag(tag_name):
        return (By.XPATH, f'//ul[@data-testid="ms-tag-list"]//li[text()="{tag_name}"]')
    @staticmethod
    def scenario6_tag_remove_button(tag_name):
        return (By.CSS_SELECTOR, f'[data-testid="ms-tag-list"] button[aria-label="Remove {tag_name}"]')

    SCENARIO7_SEARCH = (By.CSS_SELECTOR, '[data-testid="ms-search-input"]')
    SCENARIO7_FILTERED_OPTIONS = (By.CSS_SELECTOR, '[data-testid="ms-search-results"] div[role="option"]')
    SCENARIO7_CHOSEN_OPTIONS = (By.CSS_SELECTOR, '[data-testid="ms-search-chosen"] li')


class UploadPageLocators:

    # S01    
    SCENARIO1_INPUT = (By.CSS_SELECTOR, '[data-testid="fu-single-input"]')
    SCENARIO1_UPLOAD_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s01"]')

    # S02    
    SCENARIO2_INPUT = (By.CSS_SELECTOR, '[data-testid="fu-multi-input"]')
    SCENARIO2_UPLOAD_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s02"]')
    
    # S03
    SCENARIO3_INPUT = (By.CSS_SELECTOR, '[data-testid="fu-filename-input"]')
    SCENARIO3_STATUS = (By.CSS_SELECTOR, '[data-testid="fu-filename-display"]')
    
    # S04
    SCENARIO4_DIRECT_INPUT = (By.CSS_SELECTOR, '[data-testid="fu-drop-input"]')
    SCENARIO4_DROPZONE = (By.CSS_SELECTOR, '[data-testid="fu-drop-zone"]')
    
    # S05
    SCENARIO5_INPUT = (By.CSS_SELECTOR, '[data-testid="fu-type-input"]')
    SCENARIO5_ERROR = (By.CSS_SELECTOR, '[data-testid="fu-type-error"]')
    
    # S06
    SCENARIO6_INPUT = (By.CSS_SELECTOR, '[data-testid="fu-size-input"]')
    SCENARIO6_SUCCESS = (By.CSS_SELECTOR, 'p[class$="successMsg"]')
    SCENARIO6_ERROR = (By.CSS_SELECTOR, 'p[class$="errorMsg"]')
    
    # S07    
    SCENARIO7_DIRECT_INPUT = (By.CSS_SELECTOR, '[data-testid="fu-hidden-zone"] input')
    SCENARIO7_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s07"]')
    
    # S08
    SCENARIO8_INPUT = (By.CSS_SELECTOR, '[data-testid="fu-progress-file"]')
    SCENARIO8_UPLOAD_BUTTON = (By.CSS_SELECTOR, '[data-testid="fu-upload-btn"]')
    SCENARIO8_PROGRESS_BAR = (By.CSS_SELECTOR, 'div[role="progressbar"]')
  

    SCENARIO_INPUTS = {
        1:SCENARIO1_INPUT,
        3:SCENARIO3_INPUT,
        4:SCENARIO4_DIRECT_INPUT,
        5:SCENARIO5_INPUT,
        6:SCENARIO6_INPUT,
        7:SCENARIO7_DIRECT_INPUT,
        8:SCENARIO8_INPUT
    }


class IFramesPageLocators:

    # S01
    BASIC_IFRAME = (By.CSS_SELECTOR, '[data-testid="iframe-basic"]')
    NAME_INPUT = (By.CSS_SELECTOR, '[data-testid="iframe-name-input"]')
    SUBMIT_NAME_BUTTON = (By.CSS_SELECTOR, '[data-testid="iframe-submit-btn"]')
    SUBMIT_NAME_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s01"]')

    # S02
    LANGUAGE_PREFS_IFRAME = (By.CSS_SELECTOR, '[data-testid="iframe-form"]')
    LANGUAGE_DROPDOWN = (By.CSS_SELECTOR, '[data-testid="iframe-lang-select"]')
    AGREE_CHECKBOX = (By.CSS_SELECTOR, '[data-testid="iframe-agree-chk"]')
    SAVE_PREFS_BUTTON = (By.CSS_SELECTOR, '[data-testid="iframe-save-btn"]')
    SAVE_PREFS_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s02"]')

    # S03   
    MULTI_IFRAMES = {
            1: (By.CSS_SELECTOR, '[data-testid="iframe-frame-1"]'),
            2: (By.CSS_SELECTOR, 'iframe[name="frame-two"]'),
            3: (By.CSS_SELECTOR, 'iframe[title="Frame Three"]')
        }

    MULTI_IFRAME_TITLE = (By.TAG_NAME, 'h4')
    MULTI_BUTTON = (By.TAG_NAME, 'button')
    MULTI_RESULT = (By.CSS_SELECTOR, 'p[id$="result"]')

    # S04
    OUTER_IFRAME = (By.CSS_SELECTOR, '[data-testid="iframe-outer"]')
    INNER_IFRAME = (By.CSS_SELECTOR, 'iframe[title="Inner Frame"]')
    SECRET_CODE_INPUT = (By.CSS_SELECTOR, '[data-testid="iframe-inner-input"]')
    UNLOCK_BUTTON = (By.CSS_SELECTOR, '[data-testid="iframe-inner-submit"]')
    NESTED_FRAME_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s04"]')

    # S05
    DYNAMIC_CONTENT_IFRAME = (By.CSS_SELECTOR, '[data-testid="iframe-dynamic"]')
    REVEAL_CODE_INPUT = (By.CSS_SELECTOR, 'input[aria-label="Reveal code input"]')
    REVEAL_SECRET_BUTTON = (By.CSS_SELECTOR, 'button[aria-label="Reveal Secret"]')
    DYNAMIC_CONTENT_IFRAME_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s05"]')

    # S06
    VALIDATION_IFRAME = (By.CSS_SELECTOR, '[data-testid="iframe-validation"]')
    REGISTER_BUTTON = (By.CSS_SELECTOR, '[data-testid="iframe-val-submit"]')
    ERRORS = (By.CSS_SELECTOR, 'span[role="alert"]')


