from selenium.webdriver.common.by import By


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


class DragAndDropPageLocators:

    pass


class ShadowDOMPageLocators:

    pass


class InfiniteScrollPageLocators:

    pass


