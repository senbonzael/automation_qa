import pytest
import allure

@allure.feature('Advanced Level Elements')
class TestAdvancedElements:
    
    @allure.story('Dynamic Waits')
    class TestDynamicWaits:

        @allure.title('DW_001: Element appears after clicking the trigger button')
        def test_element_appears_after_click(self, wait_page):
            wait_page.click_trigger_button()
            element = wait_page.wait_for_delayed_element(2)

            assert element, 'Delayed element did not appear within 2 seconds after clicking the trigger button'
            assert element.text, 'Delayed element appeared, but its text is empty'


        @allure.title('DW_002: Element does not appear without clicking the trigger button')
        def test_element_does_not_appear_without_click(self, wait_page):
            element = wait_page.wait_for_delayed_element(20)

            assert not element, 'Delayed element appeared without clicking the trigger button'


        @allure.title('DW_004: Content appears after loading spinner completes')
        def test_content_appears_after_loading_spinner(self, wait_page):
            wait_page.click_trigger_spinner_button()
            success_message = wait_page.wait_for_loading_success_message()

            assert success_message, 'Success message did not appear after loading completed'


        @allure.title('DW_005: Success toast message is displayed')
        def test_success_toast_message(self, wait_page):
            wait_page.click_success_toast_button()
            result = wait_page.toast_message

            assert 'Success' in result, f'Expected "Success" in toast message, got: "{result}"'


        @allure.title('DW_005: Error toast message is displayed')
        def test_error_toast_message(self, wait_page):
            wait_page.click_error_toast_button()
            result = wait_page.toast_message
            
            assert 'Error' in result, f'Expected "Error" in toast message, got: "{result}"'


        @allure.title('DW_007: Counter reaches 5')
        def test_counter_reached_5(self, wait_page):
            wait_page.click_start_counter_button()
            
            assert wait_page.wait_for_counter_to_reach_five(), 'Counter did not reach 5'


        @allure.title('DW_008: Submit button becomes enabled after clicking the arm button')
        def test_button_becomes_enabled(self, wait_page):
            assert not wait_page.submit_button_is_enabled, 'Submit button is enabled on page load'

            wait_page.click_arm_button()
            assert wait_page.submit_button_is_enabled, 'Submit button remained disabled after clicking the arm button'

            result = wait_page.click_submit_button_and_get_result()
            assert 'Submit clicked' in result, f'Expected "Submit clicked" in result message, got: "{result}" result'


    @allure.story('Drag & Drop')
    class TestDragAndDrop:
        
        @allure.title('DD_001: Item can be dragged to the drop zone')
        def test_drag_item_to_dropzone(self, dragdrop_page):           
            dragdrop_page.scenario1_drop_item()
            result = dragdrop_page.scenario1_result_message

            assert 'dropped' in result, f'Result message "{result}" does not confirm that the item was dropped'

        
        @pytest.mark.parametrize('card_zone_match', 
                                 [
                                     pytest.param(('Alpha', 'A'), id = 'a'),
                                     pytest.param(('Beta', 'B'), id = 'b'),
                                     pytest.param(('Gamma', 'C'), id = 'c')
                                 ])
        @allure.title('DD_003: Card can be dragged to the matching zone')
        def test_drag_card_to_matching_zone(self, dragdrop_page, card_zone_match):
            card, drop_zone = card_zone_match
            dragdrop_page.scenario2_drag_card_to_zone(card, drop_zone)
            zone_text = dragdrop_page.scenario2_get_zone_text(drop_zone)
            matched_zones = dragdrop_page.scenario2_matched_zones

            assert card in zone_text, f'Card {card} was not found in zone {drop_zone}. Zone text: {zone_text}'
            assert len(matched_zones) == 1, f'Expected 1 matched zone, got {len(matched_zones)}: {matched_zones}'

        
        @allure.title('DD_004: All cards can be dragged to their matching zones')
        def test_drag_all_cards_to_matching_zones(self, dragdrop_page):
            dragdrop_page.scenario2_drag_card_to_zone('Alpha', 'A')
            dragdrop_page.scenario2_drag_card_to_zone('Beta', 'B')
            dragdrop_page.scenario2_drag_card_to_zone('Gamma', 'C')
            result = dragdrop_page.scenario2_result_message

            assert 'All 3 cards matched' in result, f'Expected all 3 cards to be matched, got result: "{result}"'

        
        @allure.title('DD_006: Sortable list items can be reordered')
        def test_reorder_sortable_list(self, dragdrop_page):
            item_to_move = 3
            target_position = 1
            dragdrop_page.scenario3_move_item(item_to_move, target_position)
            actual_position = dragdrop_page.scenario3_get_item_position(item_to_move)

            assert actual_position == target_position, f'Expected item {item_to_move} at position {target_position}, got position {actual_position}'

        
        @allure.title('DD_008: Todo task can be moved to Done')
        def test_move_todo_task_to_done(self, dragdrop_page):
            task_id = 2
            dragdrop_page.scenario4_make_task_done(task_id)
            
            assert dragdrop_page.scenario4_is_task_done(task_id), f'Task {task_id} was not moved to the Done column'
            assert not dragdrop_page.scenario4_is_task_todo(task_id), f'Task {task_id} is still present in the Todo column'

        
        @allure.title('DD_010:  Shape can be dropped into the correct zone')
        def test_drop_shape_to_correct_zone(self, dragdrop_page):
            shape = target_zone = 'circle'
            dragdrop_page.scenario5_drop_shape_to_zone(shape, target_zone)
            
            assert not dragdrop_page.scenario5_error_message_is_visible, 'Error message was displayed after dropping the shape into the correct zone'
            assert dragdrop_page.scenario5_is_zone_filled(target_zone), f'Correct zone "{target_zone}" did not accept shape "{shape}"'

        
        @allure.title('DD_011: Shape cannot be dropped into the wrong zone')
        def test_drop_shape_to_wrong_zone(self, dragdrop_page):
            shape = 'square'
            target_zone = 'circle'
            dragdrop_page.scenario5_drop_shape_to_zone(shape, target_zone)

            assert dragdrop_page.scenario5_error_message_is_visible, 'Error message was not displayed after dropping the shape into the wrong zone'
            assert not dragdrop_page.scenario5_is_zone_filled(target_zone), f'Shape {shape} was incorrectly accepted by the {target_zone} zone'

        
        @allure.title('DD_012: Card can be moved from Backlog to Done')
        def test_move_card_from_backlog_to_done(self, dragdrop_page):
            task = 'Fix login bug'
            dragdrop_page.scenario6_make_task_done(task)
            result = dragdrop_page.scenario6_result_message

            assert task in result, f'Task "{task}" was not found result message: "{result}"'
            assert 'Done' in result, f'Result message does not indicate that the task "{task}" was moved to Done. Result message: "{result}"'


    @allure.story('Shadow DOM')
    class TestShadowDOM:
    
        @allure.title('SD_002: Shadow DOM button is visible and enabled')
        def test_shadow_button_to_be_enabled(self, shadow_page):
            assert shadow_page.scenario1_button_is_visible, 'Shadow button is not visible'
            assert shadow_page.scenario1_button_is_enabled, 'Shadow button is not enabled'

    
        @allure.title('SD_001: Clicking Shadow DOM button increments the counter')
        def test_click_shadow_button(self, shadow_page):            
            count_before_click = shadow_page.scenario1_count
            shadow_page.scenario1_click_button()
            count_after_click = shadow_page.scenario1_count

            assert count_before_click + 1 == count_after_click, f'Shadow button click did not increment the counter: expected {count_before_click + 1}, got {count_after_click}'

    
        @pytest.mark.parametrize('host_id', [1, 2, 3])
        @allure.title('SD_004, SD_005: Shadow DOM host can be activated')
        def test_activate_one_host(self, shadow_page, host_id):
            shadow_page.scenario2_activate_host(host_id)

            assert shadow_page.wait_result_to_contain_text(2, f'Host {host_id} activated'), f'Expected "Host {host_id} activated" in result message, got: "{shadow_page.scenario_result_message(2)}"'

    
        @allure.title('SD_008: Inner nested Shadow DOM can be activated')
        def test_activate_inner_nested_shadow(self, shadow_page):
            shadow_page.scenario3_activate_inner_shadow()

            assert shadow_page.wait_result_to_contain_text(3, 'Inner shadow activated'), f'Expected "Inner shadow activated" in result message, got: "{shadow_page.scenario_result_message(3)}"'
        
    
        @allure.title('SD_009, SD_011: Shadow DOM form can be filled and submitted')
        def test_fill_shadow_form(self, shadow_page, person):
            shadow_page.scenario4_fill_form(person)
            shadow_page.scenario4_submit_form()

            assert shadow_page.wait_result_to_contain_text(4, person.full_name), f'Expected name "{person.full_name}" was not displayed in result message: {shadow_page.scenario_result_message(4)}'
            selected_role_value = shadow_page.scenario4_selected_role_value
            assert shadow_page.wait_result_to_contain_text(4, selected_role_value), f'Expected role "{selected_role_value}" was not displayed in result: {shadow_page.scenario_result_message(4)}'

    
        @allure.title('SD_012: Shadow DOM dynamic action can be triggered')
        def test_trigger_shadow_action(self, shadow_page):
            assert shadow_page.scenario5_spinner_is_visible, 'Loading spinner was not initially visible'

            shadow_page.scenario5_trigger_shadow_action()

            assert shadow_page.wait_result_to_contain_text(5, 'Dynamic shadow action triggered'), f'Expected "Dynamic shadow action triggered" in result message, got: "{shadow_page.scenario_result_message(5)}"'

    
        @allure.title('SD_013: Evaluate action works inside Shadow DOM')
        def test_execute_evaluate(self, shadow_page):
            shadow_page.scenario6_enter_text('test string')
            shadow_page.scenario6_execute()

            assert shadow_page.wait_result_to_contain_text(6, 'Evaluated'), f'Expected "Evaluated" in result message, got: "{shadow_page.scenario_result_message(6)}"'


    @allure.story('Infinite Scroll')
    class TestInfiniteScroll:

        @allure.title('SCR_001: Scrolling to the bottom appends new items')
        def test_simple_list_scroll_appends_items(self, scroll_page):           
            initial_items_count = scroll_page.scenario1_items_count
            scroll_page.scenario1_scroll_to_list_bottom()
            
            assert scroll_page.scenario1_new_items_appeared(initial_items_count), 'New items did not appear after scrolling to the bottom'


        @allure.title('SCR_003: Action button appears after scrolling and can be clicked')
        def test_scroll_to_action_button(self, scroll_page):
            scroll_page.scenario2_scroll_until_button_appears()
            scroll_page.scenario2_click_button()
            
            assert 'Clicked' in scroll_page.scenario2_result_message,  f'Unexpected result message: {scroll_page.scenario2_result_message}'


        @allure.title('SCR_004: Off-screen items are removed from the virtualized DOM')
        def test_virtualized_dom_removes_offscreen_items(self, scroll_page):
            assert scroll_page.scenario3_item_is_present(1), 'Item 1 is not present before scrolling'

            scroll_page.scenario3_scroll_to_item(50)

            assert not scroll_page.scenario3_item_is_present(1), 'Item 1 is still present in DOM after scrolling to item 50'


        @allure.title('SCR_005: Load More button appears after scrolling')
        def test_load_more_button_appears_on_scroll(self, scroll_page):
            scroll_page.scenario4_scroll_to_list_bottom(3)

            assert scroll_page.scenario4_button_is_visible, 'Load More button is not visible after scrolling'
            assert scroll_page.scenario4_button_is_clickable, 'Load More button is not clickable'

