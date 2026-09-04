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

    # S01
    SCENARIO1_ITEM = (By.CSS_SELECTOR, '[data-testid="dd-item"]')
    SCENARIO1_DROP_ZONE = (By.CSS_SELECTOR, '[data-testid="dd-drop-zone"]')
    SCENARIO1_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s01"]')

    # S02
    @staticmethod
    def scenario2_card(card_label:str):
        card_label = card_label.capitalize()
        return (By.CSS_SELECTOR, f'[data-testid="dd-card"][aria-label^="Card {card_label}"]')
    @staticmethod
    def scenario2_zone(zone_label:str):
        zone_label = zone_label.lower()
        return (By.CSS_SELECTOR, f'[data-testid="dd-zone"][data-zone-id="zone-{zone_label}"]')
    SCENARIO2_DROP_ZONES = (By.CSS_SELECTOR, '[data-testid="dd-zone"]')
    SCENARIO2_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s02"]')
    
    # S03
    SCENARIO3_ITEMS = (By.CSS_SELECTOR, '[data-testid="dd-sort-item"]')
    @staticmethod
    def scenario3_item(item_id:int):
        return (By.CSS_SELECTOR, f'[data-testid="dd-sort-item"][data-item-id="item-{item_id}"]')     
    @staticmethod
    def scenario3_list_position(position:int):
        return (By.XPATH, f'//*[@data-testid="dd-sort-item"][{position}]')

    # S04
    SCENARIO4_TODOS = (By.CSS_SELECTOR, '[data-section="scenario-s04"] [data-column-id="todo"] [data-testid="dd-task"]')
    SCENARIO4_DONES = (By.CSS_SELECTOR, '[data-section="scenario-s04"] [data-column-id="done"] [data-testid="dd-task"]')
    SCENARIO4_DONE = (By.CSS_SELECTOR, '[data-section="scenario-s04"] [data-column-id="done"]')
    @staticmethod
    def scenario4_task(task_id:int):
        return (By.CSS_SELECTOR, f'[data-testid="dd-task"][data-task-id="task-{task_id}"]')

    # S05
    @staticmethod
    def scenario5_shape(shape_type:str):
        shape_type = shape_type.lower()
        return (By.CSS_SELECTOR, f'[data-testid="dd-shape"][data-item-type="shape-{shape_type}"]')
    @staticmethod
    def scenario5_zone(shape_type:str):
        shape_type = shape_type.lower()
        return (By.CSS_SELECTOR, f'[data-testid="dd-typed-zone"][data-accepts="shape-{shape_type}"]')
    SCENARIO5_ERROR = (By.CSS_SELECTOR, '[data-testid="scenario-dd-typed"] [role="status"]')

    # S06
    @staticmethod
    def scenario6_task(task_text:str):
        return (By.XPATH, f'//article[contains(text(), "{task_text}")]')
    SCENARIO6_DONE = (By.CSS_SELECTOR, '[data-section="scenario-s06"] [data-column-id="done"]')
    SCENARIO6_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s06"]')
    

class ShadowDOMPageLocators:
    
    # S01
    SCENARIO1_SHADOW_HOST = (By.CSS_SELECTOR, '[data-testid="shadow-host-basic"]')
    SCENARIO1_BUTTON = (By.CSS_SELECTOR, '[data-testid="shadow-btn-basic"]')
    SCENARIO1_COUNT = (By.CSS_SELECTOR, 'span[id="shadow-click-count"]')
    
    # S02    
    @staticmethod
    def scenario2_host(host_id):
        return (By.CSS_SELECTOR, f'[data-testid="shadow-host"][data-host-id="host-{host_id}"]')
    SCENARIO2_BUTTON = (By.CSS_SELECTOR, '[data-testid="shadow-action-btn"]')
    
    # S03   
    SCENARIO3_OUTER_HOST = (By.CSS_SELECTOR, '[data-testid="shadow-outer-host"]')
    SCENARIO3_INNER_HOST = (By.CSS_SELECTOR, 'div[class="shadow-inner-host"]')
    SCENARIO3_BUTTON = (By.CSS_SELECTOR, '[data-testid="shadow-inner-btn"]')
    
    # S04   
    SCENARIO4_SHADOW_HOST = (By.CSS_SELECTOR, '[data-testid="shadow-form-host"]')
    SCENARIO4_NAME_INPUT = (By.CSS_SELECTOR, 'input[id="shadow-name-input"]')
    SCENARIO4_ROLE_SELECT = (By.CSS_SELECTOR, 'select[id="shadow-role-select"]')
    SCENARIO4_SUBMIT_BUTTON = (By.CSS_SELECTOR, '[data-testid="shadow-submit-btn"]')
    
    # S05    
    SCENARIO5_SHADOW_HOST = (By.CSS_SELECTOR, '[data-testid="shadow-dynamic-host"]')
    SCENARIO5_SPINNER = (By.CSS_SELECTOR, 'span[class="spinner"]')
    SCENARIO5_BUTTON = (By.CSS_SELECTOR, 'button[aria-label="Trigger Shadow Action"]')
    
    # S06    
    SCENARIO6_SHADOW_HOST = (By.CSS_SELECTOR, '[data-testid="shadow-eval-host"]')

    @staticmethod
    def scenario_result(scenario_number):
        return (By.CSS_SELECTOR, f'[data-testid="result-s0{scenario_number}"]')


class InfiniteScrollPageLocators:

    # S01
    SCENARIO1_CONTAINER = (By.CSS_SELECTOR, '[data-testid="scroll-container-simple"]')
    SCENARIO1_ITEMS = (By.CSS_SELECTOR, '[data-testid^="item-"]')
    
    # S02
    SCENARIO2_CONTAINER = (By.CSS_SELECTOR, '[data-testid="scroll-container-dynamic"]')
    SCENARIO2_ACTION_BUTTON = (By.XPATH, '//div[starts-with(@data-invoice-id, "INV-")]//button[text()="Action"]')
    SCENARIO2_RESULT = (By.CSS_SELECTOR, '[data-testid="result-s02"]')
    
    # S03
    SCENARIO3_CONTAINER = (By.CSS_SELECTOR, '[data-testid="scroll-container-virtual"]')
    @staticmethod
    def scenario3_item(item_id):
        return (By.CSS_SELECTOR, f'[data-testid="virtual-item-{item_id}"]')
    
    # S04
    SCENARIO4_CONTAINER = (By.CSS_SELECTOR, '[data-testid="scroll-container-challenge"]')
    SCENARIO4_ITEMS = (By.XPATH, '//div/span[contains(text(), "Secret Item")]')
    SCENARIO4_LOAD_BUTTON = (By.XPATH, '//div[@data-testid="scroll-container-challenge"]//button[text()="Load More"]')
