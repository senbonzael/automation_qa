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


class MultiSelectLocators:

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


class RadioPageLocators:

    TERMS_CHECKBOX = (By.CSS_SELECTOR, '[data-testid="chk-accept-terms"]')

    @staticmethod
    def plan_radiobutton(plan:str):
        return (By.CSS_SELECTOR, f'[data-testid="radio-plan-{plan.lower()}"')

    SKILL_CHECKBOXES = (By.CSS_SELECTOR, '[data-testid="chk-skill"]')

    SUBSCRIBE_CHECKBOX = (By.CSS_SELECTOR, '[data-testid="chk-newsletter"]')

    DISABLED_CHECKBOX = (By.CSS_SELECTOR, '[data-testid="chk-disabled"]')
    DISABLED_RADIOBUTTON = (By.CSS_SELECTOR, '[data-testid="radio-disabled"]')
    DISABLED_STATE_BUTTON = (By.XPATH, '//button[text()="Assert disabled state"]')
    DISABLED_STATE_MESSAGE = (By.CSS_SELECTOR, '[data-testid="result-s05"]')


class ButtonsPageLocators:

    # S01
    HOME_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-navigate-home"]')
    GO_HOME_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s01"]')
    # S02
    LOCATION_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-get-coordinates"]')
    GET_COORDINATES_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s02"]')
    # S03
    COLOR_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-get-color"]')
    COLOR_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s03"]')
    # S04
    SIZE_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-get-size"]')
    SIZE_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s04"]')
    # S05
    DISABLED_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-disabled"]')
    DISABLED_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s05"]')
    # S06
    HOLD_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-click-hold"]')
    HOLD_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s06"]')
    # S07
    DOUBLE_CLICK_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-double-click"]')
    DOUBLE_CLICK_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s07"]')
    # S08
    RIGHT_CLICK_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-right-click"]')
    RIGHT_CLICK_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s08"]')


class LinksPageLocators:

    # S01
    ABOUT_US_LINK = (By.CSS_SELECTOR, '[data-testid="link-internal-about"]')
    # S02
    SELENIUM_COURSE_LINK = (By.CSS_SELECTOR, '[data-testid="link-external-course"]')
    # S03
    BROKEN_LINK = (By.CSS_SELECTOR, '[data-testid="link-broken-same"]')
    # S06
    ANCHOR_LINK = (By.CSS_SELECTOR, '[data-testid="link-text-anchor"]')
    # S07 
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


class InputPageLocators:

    # S01
    MOVIE_FIELD = (By.CSS_SELECTOR, '[data-testid="input-movie-name"]')
    SUBMIT_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-submit-movie"]')
    MOVIE_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s01"]')

    # S02
    APPEND_FIELD = (By.CSS_SELECTOR, '[data-testid="input-append"]')
    APPEND_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s02"]')

    # S03  
    FIELD_TO_READ = (By.CSS_SELECTOR, '[data-testid="input-read-value"]')
    READ_VALUE_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-read-value"]')
    READ_VALUE_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s03"]')

    # S04
    FIELD_TO_CLEAR = (By.CSS_SELECTOR, '[data-testid="input-clear"]')
    CLEAR_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-clear-field"]')
    CLEAR_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s04"]')

    # S05 
    DISABLED_FIELD = (By.CSS_SELECTOR, '[data-testid="input-disabled"]')
    DISABLED_FIELD_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s05"]')

    # S06
    READONLY_FIELD = (By.CSS_SELECTOR, '[data-testid="input-readonly"]')
    READONLY_FIELD_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s06"]')


class DropdownPageLocators:

    # S01
    FRUIT_DROPDOWN = (By.CSS_SELECTOR, '[data-testid="fruit-select"]')
    FRUIT_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s01"]')

    # S02
    COUNTRY_DROPDOWN = (By.CSS_SELECTOR, '[data-testid="country-select"]')

    # S03
    LANGUAGE_DROPDOWN = (By.CSS_SELECTOR, '[data-testid="language-select"]')
    LANGUAGE_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s03"]')

    # S04
    SUPERHEROES_DROPDOWN = (By.CSS_SELECTOR, '[data-testid="hero-select"]')

    # S05
    PRIORITY_BUTTON = (By.XPATH, '//button[text()="Choose priority"]')
    PRIORITY_LISTBOX = (By.CSS_SELECTOR, '[data-testid="priority-dropdown-list"]')
    @staticmethod
    def priority_option(priority):
        return (By.CSS_SELECTOR, f'[data-priority-value="{priority}"]')
    PRIORITY_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s05"]')

    # S06
    CITY_COMBOBOX = (By.ID, 'citySearch')
    VISIBLE_CITY_LIST = (By.XPATH, '//ul[@data-testid="city-results"]//button/span[1]')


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


class ModalWindowsPageLocators:

    # S01
    OPEN_SIMPLE_MODAL_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-open-simple-modal"]')
    SIMPLE_MODAL = (By.CSS_SELECTOR, '[data-testid="modal-simple"]')
    SIMPLE_MODAL_CLOSE_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-close-simple-modal"]')
    SIMPLE_MODAL_RESULT_MESSAGE = (By.CSS_SELECTOR, '[data-testid="result-s01"]')

    # S02
    HARD_COURSE_CARD_HEADER = (By.XPATH, "//article[.//p[text()='Hard course']]//h4")
    HARD_COURSE_CARD_DETAILS_BUTTON = (By.XPATH, "//article[.//p[text()='Hard course']]//button[@data-testid='btn-open-course']")
    CARD_MODAL = (By.CSS_SELECTOR, '[data-testid="modal-card"]')
    CARD_MODAL_HEADER = (By.XPATH, '//div[@data-testid="modal-card"]//h3')
    CARD_MODAL_CLOSE_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-close-course"]')
    CARD_MODAL_RESULT_MESSAGE = (By.CSS_SELECTOR, '[data-testid="result-s02"]')

    # S03
    OPEN_DYNAMIC_MODAL_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-open-dynamic-modal"]')
    DYNAMIC_MODAL_CONFIRM_BUTTON = (By.CSS_SELECTOR, 'button[id^="confirm-modal"]')
    DYNAMIC_MODAL_RESULT_MESSAGE = (By.CSS_SELECTOR, '[data-testid="result-s03"]')

    # S04
    OPEN_CHALLENGE_MODAL_BUTTON = (By.CSS_SELECTOR, '[data-testid="btn-open-challenge-modal"]')
    CHALLENGE_MODAL = (By.CSS_SELECTOR, '[data-testid="scenario-modal-challenge"] [role="dialog"]')
    CHALLENGE_MODAL_ACCEPT_BUTTON = (By.CSS_SELECTOR, '[aria-label="Accept terms"]')
    CHALLENGE_MODAL_RESULT_MESSAGE = (By.CSS_SELECTOR, '[data-testid="result-s04"]')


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
