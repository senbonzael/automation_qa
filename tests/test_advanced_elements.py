from pages.advanced_elements_page import DragAndDropPage, DynamicWaitsPage, InfiniteScrollPage, ShadowDOMPage
import pytest

class TestAdvancedElements:

# ДОБАВИТЬ ФИКСТУРЫ СОЗДАНИЯ СТРАНИЦ
# АССЕРТЫ ДОБАВИТЬ НАДО СРОЧНО    

    class TestDynamicWaits:

        def test_element_appears_after_click(self, driver):
            wait_page = DynamicWaitsPage(driver)
            wait_page.open()

            wait_page.click_trigger_button()
            element = wait_page.wait_for_delayed_element(2)

            assert element, 'Delayed element did not appear in 2 seconds after click'
            assert element.text, 'Element text is empty'

        def test_element_does_not_appear_without_click(self, driver):
            wait_page = DynamicWaitsPage(driver)
            wait_page.open()

            element = wait_page.wait_for_delayed_element(20)

            assert not element, 'Delayed element appeared without clicking the button'

        def test_content_appears_after_loading_spinner(self, driver):
            wait_page = DynamicWaitsPage(driver)
            wait_page.open()

            wait_page.click_trigger_spinner_button()
            success_message = wait_page.wait_for_loading_success_message()

            assert success_message, 'Success message did not appear after spinner disappeared'

        def test_success_toast_message(self, driver):
            wait_page = DynamicWaitsPage(driver)
            wait_page.open()

            wait_page.click_success_toast_button()

            assert 'Success' in wait_page.toast_message, 'Incorrect success toast message text'

        def test_error_toast_message(self, driver):
            wait_page = DynamicWaitsPage(driver)
            wait_page.open()

            wait_page.click_error_toast_button()

            assert 'Error' in wait_page.toast_message, 'Incorrect error toast message text'

        def test_counter_reached_5(self, driver):
            wait_page = DynamicWaitsPage(driver)
            wait_page.open()

            wait_page.click_start_counter_button()
            
            assert wait_page.wait_for_counter_to_reach_five(), 'Counter did not reach 5'

        def test_button_becomes_enabled(self, driver):
            wait_page = DynamicWaitsPage(driver)
            wait_page.open()

            assert not wait_page.submit_button_is_enabled, ' Submit button is not disabled on load'

            wait_page.click_arm_button()
            assert wait_page.submit_button_is_enabled, 'Submit button is disabled after click and wait for 3 seconds'

            result = wait_page.click_submit_button_and_get_result()
            assert 'Submit clicked' in result, 'Incorrect message after clicking Submit button'


    class TestDragAndDrop:
        
        def test_drag_item_to_dropzone(self, driver):
            dragdrop_page = DragAndDropPage(driver)
            dragdrop_page.open()

            dragdrop_page.scenario1_drop_item()
            result = dragdrop_page.scenario1_result_message

            assert 'dropped' in result, f'Result message "{result}" does not confirm that the item was dropped'

        
        @pytest.mark.parametrize('card_zone_match', 
                                 [
                                     pytest.param(('Alpha', 'A'), id = 'a'),
                                     pytest.param(('Beta', 'B'), id = 'b'),
                                     pytest.param(('Gamma', 'C'), id = 'c')
                                 ])
        def test_drag_card_to_matching_zone(self, driver, card_zone_match):
            dragdrop_page = DragAndDropPage(driver)
            dragdrop_page.open()

            card, drop_zone = card_zone_match
            dragdrop_page.scenario2_drag_card_to_zone(card, drop_zone)

            assert card in dragdrop_page.scenario2_get_zone_text(drop_zone), f'Card {card} was not placed in zone {drop_zone}'
            assert len(dragdrop_page.scenario2_matched_zones) == 1, 'Unexpected number of matched zones'

        
        def test_drag_all_cards_to_matching_zones(self, driver):
            dragdrop_page = DragAndDropPage(driver)
            dragdrop_page.open()

            dragdrop_page.scenario2_drag_card_to_zone('Alpha', 'A')
            dragdrop_page.scenario2_drag_card_to_zone('Beta', 'B')
            dragdrop_page.scenario2_drag_card_to_zone('Gamma', 'C')

            assert 'All 3 cards matched' in dragdrop_page.scenario2_result_message, 'Not all cards were matched with their correct zones' 

        
        def test_reorder_sortable_list(self, driver):
            dragdrop_page = DragAndDropPage(driver)
            dragdrop_page.open()

            item_to_move = 3
            target_position = 1
            dragdrop_page.scenario3_move_item(item_to_move, target_position)

            assert dragdrop_page.scenario3_get_item_position(item_to_move) == target_position, f'Item {item_to_move} was not moved to position {target_position}'

        
        def test_move_todo_task_to_done(self, driver):
            dragdrop_page = DragAndDropPage(driver)
            dragdrop_page.open()

            task_id = 2
            dragdrop_page.scenario4_make_task_done(task_id)
            
            assert dragdrop_page.scenario4_is_task_done(task_id), f'Task {task_id} was not moved to the Done column'
            assert not dragdrop_page.scenario4_is_task_todo(task_id), f'Task {task_id} is still present in the Todo column'

        
        def test_drop_shape_to_correct_zone(self, driver):
            dragdrop_page = DragAndDropPage(driver)
            dragdrop_page.open()

            shape = target_zone = 'circle'
            dragdrop_page.scenario5_drop_shape_to_zone(shape, target_zone)
            
            assert not dragdrop_page.scenario5_error_message_is_visible, 'Error message was displayed after dropping the shape into the correct zone'
            assert dragdrop_page.scenario5_is_zone_filled(target_zone), f'Shape {shape} was not accepted by the correct zone'

        
        def test_drop_shape_to_wrong_zone(self, driver):
            dragdrop_page = DragAndDropPage(driver)
            dragdrop_page.open()

            shape = 'square'
            target_zone = 'circle'
            dragdrop_page.scenario5_drop_shape_to_zone(shape, target_zone)

            assert dragdrop_page.scenario5_error_message_is_visible, 'Error message was not displayed after dropping the shape into the wrong zone'
            assert not dragdrop_page.scenario5_is_zone_filled(target_zone), f'Shape {shape} was incorrectly accepted by the {target_zone} zone'

        
        def test_move_card_from_backlog_to_done(self, driver):
            dragdrop_page = DragAndDropPage(driver)
            dragdrop_page.open()

            task = 'Fix login bug'
            dragdrop_page.scenario6_make_task_done(task)

            assert task in dragdrop_page.scenario6_result_message, f'Task "{task}" was not found in the result message'
            assert 'Done' in dragdrop_page.scenario6_result_message, 'Result message does not indicate that the task was moved to Done'


    class TestShadowDOM:
        @pytest.mark.testik
        def test_shadow_button_to_be_enabled(self, driver):
            shadow_page = ShadowDOMPage(driver)
            shadow_page.open()

            assert shadow_page.scenario1_button_is_visible, 'Shadow button is not visible'
            assert shadow_page.scenario1_button_is_enabled, 'Shadow button is not enabled'

        @pytest.mark.testik
        def test_click_shadow_button(self, driver):
            shadow_page = ShadowDOMPage(driver)
            shadow_page.open()

            count_before_click = shadow_page.scenario1_count
            shadow_page.scenario1_click_button()
            count_after_click = shadow_page.scenario1_count

            assert count_before_click + 1 == count_after_click, f'Shadow button click did not increment the counter: expected {count_before_click + 1}, got {count_after_click}'

        @pytest.mark.testik
        @pytest.mark.parametrize('host_id', [1, 2, 3])
        def test_activate_one_host(self, driver, host_id):
            shadow_page = ShadowDOMPage(driver)
            shadow_page.open()

            shadow_page.scenario2_activate_host(host_id)

            assert shadow_page.wait_result_to_contain_text(2, f'Host {host_id} activated'), f'Host {host_id} was not activated. Result message: {shadow_page.scenario_result_message(2)}'

        @pytest.mark.testik
        def test_activate_inner_nested_shadow(self, driver):
            shadow_page = ShadowDOMPage(driver)
            shadow_page.open()

            shadow_page.scenario3_activate_inner_shadow()

            assert shadow_page.wait_result_to_contain_text(3, 'Inner shadow activated'), f'Inner shadow button was not activated. Result message: {shadow_page.scenario_result_message(3)}'
        
        @pytest.mark.testik
        def test_fill_shadow_form(self, driver, person):
            shadow_page = ShadowDOMPage(driver)
            shadow_page.open()

            shadow_page.scenario4_fill_form(person)
            shadow_page.scenario4_submit_form()

            assert shadow_page.wait_result_to_contain_text(4, person.full_name), f'Expected name "{person.full_name}" was not displayed in result message: {shadow_page.scenario_result_message(4)}'
            assert shadow_page.wait_result_to_contain_text(4, person.role.lower()), f'Expected role "{person.role}" was not displayed in result: {shadow_page.scenario_result_message(4)}'

        @pytest.mark.testik
        def test_trigger_shadow_action(self, driver):
            shadow_page = ShadowDOMPage(driver)
            shadow_page.open()

            assert shadow_page.scenario5_spinner_is_visible, 'Loading spinner was not initially visible'

            shadow_page.scenario5_trigger_shadow_action()

            assert shadow_page.wait_result_to_contain_text(5, 'Dynamic shadow action triggered'), f'Shadow action was not triggered. Result message: {shadow_page.scenario_result_message(5)}'

        @pytest.mark.testik
        def test_execute_evaluate(self, driver):
            shadow_page = ShadowDOMPage(driver)
            shadow_page.open()

            shadow_page.scenario6_enter_text('test string')
            shadow_page.scenario6_execute()

            assert shadow_page.wait_result_to_contain_text(6, 'Evaluated'), f'Shadow DOM evaluation was not executed. Result message: {shadow_page.scenario_result_message(6)}'


    class TestInfiniteScroll:

        def test(self, driver):
            scroll_page = InfiniteScrollPage(driver)
            scroll_page.open()
        