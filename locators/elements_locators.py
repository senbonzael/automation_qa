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

class RadioPageLocators:

    # Scenario 1
    YES_RADIO_1 = (By.CSS_SELECTOR, '[data-testid="radio-yes-1"]')
    NO_RADIO_1 = (By.CSS_SELECTOR, '[data-testid="radio-no-1"]')
    # Scenario 2
    YES_RADIO_2 = (By.CSS_SELECTOR, '[data-testid="radio-yes-2"]')
    NO_RADIO_2 = (By.CSS_SELECTOR, '[data-testid="radio-no-2"]')
    # Scenario 3
    YES_RADIO_3 = (By.CSS_SELECTOR, '[data-testid="radio-yes-3"]')
    NO_RADIO_3 = (By.CSS_SELECTOR, '[data-testid="radio-no-3"]')
    # Scenario 4
    FOO_RADIO_4 = (By.CSS_SELECTOR, '[data-testid="radio-foo"]')
    BAR_RADIO_4 = (By.CSS_SELECTOR, '[data-testid="radio-bar"]')
    # Scenario 5
    GOING_RADIO_5 = (By.CSS_SELECTOR, '[data-testid="radio-going"]')
    NOT_GOING_RADIO_5 = (By.CSS_SELECTOR, '[data-testid="radio-not-going"]')
    MAYBE_RADIO_5 = (By.CSS_SELECTOR, '[data-testid="radio-maybe"]')
    # Scenario 6
    REMEMBER_ME_CHECKBOX = (By.CSS_SELECTOR, '[data-testid="checkbox-remember-me"]')
    # Scenario 7
    AGREE_CHECKBOX = (By.CSS_SELECTOR, '[data-testid="checkbox-terms"]')


class MultiSelectLocators:

    # Senario 4
    ALL_FRAMEWORKS_LIST = (By.CSS_SELECTOR, '[data-testid="tech-checkbox-group"] input')
    SELECTED_OUTPUT = (By.CSS_SELECTOR, '[data-testid="tech-selected-output"] span')
