from selenium.webdriver.common.by import By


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


