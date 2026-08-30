from selenium.common import TimeoutException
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


class InfiniteScrollPage(BasePage):

    PAGE_URL = '/infinite-scroll'
    locators = InfiniteScrollPageLocators()

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        return super().open(self.PAGE_URL)
        