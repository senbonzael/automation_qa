from selenium.common import TimeoutException
from data.data import Person
from pages.base_page import BasePage
from locators.advanced_elements_locators import DragAndDropPageLocators, DynamicWaitsPageLocators, InfiniteScrollPageLocators, ShadowDOMPageLocators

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
        return self.element_contains_text('5', self.locators.COUNTER, error_message='Counter did not reach 5')
    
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


class DragAndDropPage(BasePage):

    PAGE_URL = '/drag-drop'
    locators = DragAndDropPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)
    
    def _drag_and_drop(self, source, target):
        self.action.drag_and_drop(source, target).perform()

    def scenario1_drop_item(self):
        item = self.element_is_clickable(self.locators.SCENARIO1_ITEM)
        target = self.element_is_visible(self.locators.SCENARIO1_DROP_ZONE)
        self._drag_and_drop(item, target)

    @property
    def scenario1_result_message(self):
        return self.element_is_visible(self.locators.SCENARIO1_RESULT).text

    def scenario2_drag_card_to_zone(self, card_label, target_zone_label):
        card = self.element_is_clickable(self.locators.scenario2_card(card_label))
        target = self.element_is_visible(self.locators.scenario2_zone(target_zone_label))
        self._drag_and_drop(card, target)

    def scenario2_get_zone_text(self, zone_label):
        return self.element_is_visible(self.locators.scenario2_zone(zone_label)).text
    
    @property
    def scenario2_matched_zones(self):
        all_zones = self.elements_are_visible(self.locators.SCENARIO2_DROP_ZONES)
        return [zone.text for zone in all_zones if 'Drop here' not in zone.text]
    
    @property
    def scenario2_result_message(self):
        return self.element_is_visible(self.locators.SCENARIO2_RESULT).text

    def scenario3_move_item(self, item_id, target_position):
        item = self.element_is_clickable(self.locators.scenario3_item(item_id))
        position = self.element_is_visible(self.locators.scenario3_list_position(target_position))
        self._drag_and_drop(item, position)

    def scenario3_get_item_position(self, item_id):
        all_items = self.elements_are_visible(self.locators.SCENARIO3_ITEMS)
        item = self.element_is_visible(self.locators.scenario3_item(item_id))
        return all_items.index(item)+1

    def scenario4_make_task_done(self, task_id):
        task = self.element_is_clickable(self.locators.scenario4_task(task_id))
        done_zone = self.element_is_visible(self.locators.SCENARIO4_DONE)
        self._drag_and_drop(task, done_zone)
        
    def scenario4_is_task_done(self, task_id):
        done_tasks = self.elements_are_visible(self.locators.SCENARIO4_DONES)
        return self.element_is_visible(self.locators.scenario4_task(task_id)) in done_tasks

    def scenario4_is_task_todo(self, task_id):
        todo_tasks = self.elements_are_visible(self.locators.SCENARIO4_TODOS)
        return self.element_is_visible(self.locators.scenario4_task(task_id)) in todo_tasks

    def scenario5_drop_shape_to_zone(self, shape_type, zone_shape_type):
        shape = self.element_is_clickable(self.locators.scenario5_shape(shape_type))
        zone = self.element_is_visible(self.locators.scenario5_zone(zone_shape_type))
        self.scroll_to_element(zone)
        self._drag_and_drop(shape, zone)

    def scenario5_is_zone_filled(self, zone_shape_type):
        return 'Placed' in self.element_is_visible(self.locators.scenario5_zone(zone_shape_type)).text
    
    @property
    def scenario5_error_message_is_visible(self):
        try:
            self.element_is_visible(self.locators.SCENARIO5_ERROR)
            return True
        except TimeoutException:
            return False

    def scenario6_make_task_done(self, task_text):
        task = self.element_is_clickable(self.locators.scenario6_task(task_text))
        done_zone = self.element_is_visible(self.locators.SCENARIO6_DONE)
        self._drag_and_drop(task, done_zone)

    @property
    def scenario6_result_message(self):
        return self.element_is_visible(self.locators.SCENARIO6_RESULT).text


class ShadowDOMPage(BasePage):

    PAGE_URL = '/shadow-dom'
    locators = ShadowDOMPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)
    
    def wait_result_to_contain_text(self, scenario:int, target_text:str):
        return self.element_contains_text(target_text, self.locators.scenario_result(scenario))
    
    def scenario_result_message(self, scenario:int):
        return self.element_is_visible(self.locators.scenario_result(scenario)).text

    def scenario1_click_button(self):
        self.get_clickable_shadow_element(self.locators.SCENARIO1_SHADOW_HOST, self.locators.SCENARIO1_BUTTON).click()

    @property
    def scenario1_button_is_visible(self):
        return self.get_shadow_element(self.locators.SCENARIO1_SHADOW_HOST, self.locators.SCENARIO1_BUTTON).is_displayed()
    
    @property
    def scenario1_button_is_enabled(self):
        return self.get_shadow_element(self.locators.SCENARIO1_SHADOW_HOST, self.locators.SCENARIO1_BUTTON).is_enabled()
    
    @property
    def scenario1_count(self):
        try:
            return int(self.get_shadow_element(self.locators.SCENARIO1_SHADOW_HOST, self.locators.SCENARIO1_COUNT).text)
        except ValueError:
            return None

    def scenario2_activate_host(self, host_id:int):
        button = self.get_clickable_shadow_element(
            self.locators.scenario2_host(host_id),
            self.locators.SCENARIO2_BUTTON
        )
        button.click()

    def scenario3_activate_inner_shadow(self):
        button = self.get_clickable_nested_shadow_element(self.locators.SCENARIO3_OUTER_HOST, self.locators.SCENARIO3_INNER_HOST, self.locators.SCENARIO3_BUTTON)
        button.click()

    @property
    def _scenario4_role_select(self):
        role_select = self.get_clickable_shadow_element(self.locators.SCENARIO4_SHADOW_HOST, self.locators.SCENARIO4_ROLE_SELECT)
        return self.dropdown(role_select)
    
    def scenario4_fill_form(self, person:Person):
        name_input = self.get_clickable_shadow_element(self.locators.SCENARIO4_SHADOW_HOST, self.locators.SCENARIO4_NAME_INPUT)
        self._scenario4_role_select.select_by_visible_text(person.role)
        name_input.send_keys(person.full_name)

    @property
    def scenario4_selected_role_value(self):
        return self._scenario4_role_select.first_selected_option.get_attribute('value')

    def scenario4_submit_form(self):
        self.get_clickable_shadow_element(self.locators.SCENARIO4_SHADOW_HOST, self.locators.SCENARIO4_SUBMIT_BUTTON).click()

    def scenario5_trigger_shadow_action(self):
        self.get_clickable_shadow_element(self.locators.SCENARIO5_SHADOW_HOST, self.locators.SCENARIO5_BUTTON).click()

    @property
    def scenario5_spinner_is_visible(self):
        try: 
            self.get_shadow_element(self.locators.SCENARIO5_SHADOW_HOST, self.locators.SCENARIO5_SPINNER)
            return True
        except TimeoutException:
            return False
        
    @property
    def _scenario6_shadow_host(self):
        return self.element_is_present(self.locators.SCENARIO6_SHADOW_HOST)

    def scenario6_enter_text(self, text:str):
        self.driver.execute_script("return arguments[0].shadowRoot.querySelector('input');", self._scenario6_shadow_host).send_keys(text)

    def scenario6_execute(self):
        self.driver.execute_script("arguments[0].shadowRoot.querySelector('button').click();", self._scenario6_shadow_host)


class InfiniteScrollPage(BasePage):

    PAGE_URL = '/infinite-scroll'
    locators = InfiniteScrollPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)
    
    def scenario1_scroll_to_list_bottom(self):
        container = self.element_is_visible(self.locators.SCENARIO1_CONTAINER)
        self.scroll_to_bottom_of_element(container)
        
    def scenario1_new_items_appeared(self, initial_count):
        try:
            self.wait_for_new_elements(self.locators.SCENARIO1_ITEMS, initial_count)
            return True
        except TimeoutException:
            return False
    
    @property
    def scenario1_items_count(self):
        return len(self.elements_are_present(self.locators.SCENARIO1_ITEMS))

    def scenario2_scroll_until_button_appears(self):
        container = self.element_is_visible(self.locators.SCENARIO2_CONTAINER)
        for _ in range(10):
            if self.scenario2_button_is_visible:
                return
            self.scroll_to_bottom_of_element(container)
        raise TimeoutException('Action button did not appear during scrolling')

    def scenario2_click_button(self):
        self.element_is_clickable(self.locators.SCENARIO2_ACTION_BUTTON).click()
    
    @property
    def scenario2_button_is_visible(self):
        try:
            self.element_is_visible(self.locators.SCENARIO2_ACTION_BUTTON, 1.5)
            return True
        except TimeoutException: 
            return False
        
    @property
    def scenario2_result_message(self):
        return self.element_is_visible(self.locators.SCENARIO2_RESULT).text

    def scenario3_scroll_to_item(self, item_id:int):
        container = self.element_is_visible(self.locators.SCENARIO3_CONTAINER)
        for _ in range(15):
            try:
                self.element_is_present(self.locators.scenario3_item(item_id), timeout=0.5)
                return
            except TimeoutException:
                self.scroll_element(container)
        raise TimeoutException(f'Item {item_id} did not appear during scrolling')
    
    def scenario3_item_is_present(self, item_id:int):
        try:
            self.element_is_present(self.locators.scenario3_item(item_id), 1)
            return True
        except TimeoutException:
            return False

    def scenario4_scroll_to_list_bottom(self, scroll_count:int):
        container = self.element_is_visible(self.locators.SCENARIO4_CONTAINER)
        for _ in range(scroll_count):
            initial_items_count = len(self.driver.find_elements(*self.locators.SCENARIO4_ITEMS))
            self.scroll_to_bottom_of_element(container)
            try:
                self.wait_for_new_elements(self.locators.SCENARIO4_ITEMS, initial_items_count, 5)
            except TimeoutException:
                return

    @property
    def scenario4_button_is_visible(self):
        try:
            self.element_is_visible(self.locators.SCENARIO4_LOAD_BUTTON)   
            return True
        except TimeoutException:
            return False
    
    @property
    def scenario4_button_is_clickable(self):
        try:
            self.element_is_clickable(self.locators.SCENARIO4_LOAD_BUTTON) 
            return True
        except TimeoutException:
            return False
        