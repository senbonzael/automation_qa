from pages.base_page import BasePage
from locators.elements_locators import FormsPageLocators, RadioPageLocators, MultiSelectLocators
import random


class FormsPage(BasePage):

    PAGE_URL = '/forms'
    locators = FormsPageLocators()

    def __init__(self, driver):
        super().__init__(driver)
    
    def open(self):
        super().open(self.PAGE_URL)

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
            self.element_is_clickable(self.locators.interests_checkbox(interest)).click()

    def fill_all_required_fields(self, person):
        self.element_is_visible(self.locators.FIRST_NAME).send_keys(person.first_name)
        self.element_is_visible(self.locators.LAST_NAME).send_keys(person.last_name)
        self.element_is_visible(self.locators.EMAIL).send_keys(person.email)
        self.element_is_visible(self.locators.PHONE).send_keys(person.phone)
        self.element_is_visible(self.locators.DATE_OF_BIRTH).send_keys(person.date_of_birth)
        self.element_is_clickable(self.locators.gender_radiobutton(person.gender)).click()
        self.choose_country(person.country)
        self.element_is_visible(self.locators.CITY).send_keys(person.city)
        self.element_is_visible(self.locators.PASSWORD).send_keys(person.password)
        self.element_is_visible(self.locators.CONFIRM_PASSWORD).send_keys(person.password)
        self.element_is_clickable(self.locators.AGREE_CHECKBOX).click()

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

    # def is_button_selected(self, locator):
    #     return self.element_is_present(locator).is_selected()

    def click_radiobutton(self, scenario, option):
        self.element_is_clickable(self.locators.radiobutton(scenario, option)).click()

    def select_checkbox(self, scenario):
        self.element_is_clickable(self.locators.checkbox(scenario)).click()

    def all_scenario_buttons(self, scenario):
        return self.elements_are_present(self.locators.all_scenario_radios(scenario))
    
    def selected_radiobuttons(self, scenario):
        radiobuttons = self.all_scenario_buttons(scenario)
        selected = [option for option in radiobuttons if option.is_selected()]
        return(selected)
    
    def selected_radiobutton_value(self, scenario):
        if len(self.selected_radiobuttons(scenario)) > 1:
            raise AssertionError('More than one radiobuttons selected')
        button = self.selected_radiobuttons(scenario)[0]
        return(button.get_attribute('value'))

        




    

        
