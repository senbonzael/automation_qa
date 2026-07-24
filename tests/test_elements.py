from pages.elements_page import AlertsDialogsPage, FormsPage, RadioPage, MultiSelectPage, TabsWindowsPage, WebTablePage, ButtonsPage, LinksPage, UploadPage, DynamicWaitsPage
from time import sleep
import pytest
from config import TEST_FILES
from scenarios import RADIO_SCENARIOS

class TestElements:
    
    # class TestForms:
        
    #     def test_fill_the_form(self, driver, person):
    #         forms_page = FormsPage(driver)
            
    #         forms_page.open()
    #         forms_page.fill_all_fields(person)
    #         forms_page.submit()
    #         assert forms_page.success_message.is_displayed(),\
    #             'No success message after submitting fullfilled form'


    # class TestMultiSelect:
    #     def test_selected_checkboxes_output(self, driver):
    #         multiselect_page = MultiSelectPage(driver)
    #         multiselect_page.open()
    #         multiselect_page.select_random_frameworks()

    #         expected_result = multiselect_page.get_selected_frameworks()
    #         actual_result = multiselect_page.selected_frameworks_output

    #         assert expected_result == actual_result,\
    #             'Selected checkboxes haven\'t been printed in output message'


    # class TestRadio:
        
    #     @pytest.mark.parametrize('scenarios', RADIO_SCENARIOS)
    #     def test_selecting_radio_deselects_previous(self, driver, scenarios):
            
    #         scenario_id, first_option, second_option = scenarios
            
    #         radio_page = RadioPage(driver)
    #         radio_page.open()

    #         radio_page.click_radiobutton(scenario_id, first_option)
    #         assert radio_page.selected_option(scenario_id)==first_option
    #         radio_page.click_radiobutton(scenario_id, second_option)
    #         assert radio_page.selected_option(scenario_id)==second_option


    # class TestWebTable:
    #     # ПЕРЕПИСАТЬ МЕТОДЫ
    #     # xpath .//ancestor:: - найти родительский элемент

    #     def test_total_price(self, driver):
    #         table_page = WebTablePage(driver)
    #         table_page.open()
    #         table = table_page.get_table(1)

    #         total_price = table.footer_cell(2)
    #         price_list_sum = sum(table.column(2))

    #         assert total_price == price_list_sum, 'The sum of prices does not match the total amount'

    #     @pytest.mark.parametrize('name', ('Chatterjee', 'Raj', 'Man'))
    #     def test_mark_person_as_present(self, driver, name):
    #         table_page = WebTablePage(driver)
    #         table_page.open()
    #         table = table_page.get_table(2)

    #         row = table.get_row_num_by_value(name)
    #         column = table.get_column_num_by_header('Present/Absent')

    #         checkbox = table_page.get_checkbox_in_cell(table.cell(row, column))
    #         checkbox.click()
    #         assert checkbox.is_selected()

    #     @pytest.mark.parametrize('header', ('Dessert (100g)', 'Calories', 'Fat (g)', 'Carbs (g)', 'Protein (g)', 'Cholesterol(mg)'))
    #     def test_sorting(self, driver, header):
    #         table_page = WebTablePage(driver)
    #         table_page.open()
    #         table = table_page.get_table(3)

    #         col_num = table.get_column_num_by_header(header)
            
    #         before_sorting = table.column(col_num)
    #         table_page.click_header_to_sort(col_num)
    #         after_sorting = table.column(col_num)
            
    #         assert after_sorting == sorted(before_sorting), f'Sorting by {header} not working well'

    #         table_page.click_header_to_sort(col_num)
    #         after_reverse_sorting = table.column(col_num)
            
    #         assert after_reverse_sorting == sorted(before_sorting, reverse=True), f'Reverse sorting by {header} not working well'


    # class TestButtons:


    #     def test_click_home_button_and_come_back(self, driver):
    #         page = ButtonsPage(driver)
    #         page.open()
    #         start_url = page.url
    #         page.click_home_button()
    #         home_page_url = page.url
    #         page.go_back()
    #         new_url = page.url
    #         assert home_page_url == 'https://letcode.in/' , 'Browser didn\'t go to Home page'
    #         assert start_url == new_url, 'Browser didn\'t come back to Buttons page'
             

    #     def test_button_position(self, driver):
    #         required_x = 310
    #         required_y = 350

    #         page = ButtonsPage(driver)
    #         page.open()
    #         position = page.location_button_x_and_y
    #         assert position['x'] == required_x, 'Incorrect button X possition'
    #         assert position['y'] == required_y, 'Incorrect button Y possition'      
            

    #     def test_button_color(self, driver):
    #         required_button_color = 'rgb(13, 148, 136)'

    #         page = ButtonsPage(driver)
    #         page.open()
    #         assert page.color_button_rgb == required_button_color, 'Incorrect button color'
            

    #     def test_button_size(self, driver):
    #         required_button_height = 48
    #         required_button_width = 173

    #         page = ButtonsPage(driver)
    #         page.open()
    #         size = page.tall_fat_button_size
    #         assert size['height'] == required_button_height, 'Incorrect button height'
    #         assert size['width'] == required_button_width, 'Incorrect button width'

            
    #     def test_button_is_disabled(self, driver):
    #         page = ButtonsPage(driver)
    #         page.open()
    #         assert page.disabled_button_is_disabled, 'Disabled button is enabled'

            
    #     def test_button_has_been_long_pressed(self, driver):
    #         page = ButtonsPage(driver)
    #         page.open()
    #         page.click_and_hold_button()
    #         assert page.hold_button_text == 'Button has been long pressed', 'Button hasn\'t been pressed'


    # class TestLinks:
        
    #     def test_new_tab_link(self, driver):
    #         link_page = LinksPage(driver)
    #         link_page.open()

    #         link_url = link_page.open_selenium_course_link()
    #         current_url = link_page.url
    #         assert link_url == current_url, "Link url doesn\'t match actual url after opening it"

    #     @pytest.mark.parametrize('status_code', ( 201, 204, 301, 400, 401, 403, 404))
    #     def test_status_code_button(self, driver, status_code):
    #         link_page = LinksPage(driver)
    #         link_page.open()
    #         button = link_page.click_status_code_button(status_code)
    #         status = link_page.status_message

    #         assert status['code'] in button.text, "Incorrect status message code"
    #         assert status['text'] in button.text, "Incorrect status message text"

    #     def test_broken_link(self, driver):
    #         link_page = LinksPage(driver)
    #         link_page.open()

    #         status_code = link_page.get_broken_link_status_code()
    #         assert status_code == 500, "Incorrect broken link status code"


    # class TestUpload:

    #     def test_upload_single_file(self, driver, test_file_txt):
    #         upload_page = UploadPage(driver)
    #         upload_page.open()

    #         file = upload_page.upload_single_file(test_file_txt)
    #         result = upload_page.single_file_upload_result

    #         assert file in result, 'Uploaded file was not displayed at result area'


    #     def test_upload_multiple_files(self, driver):
    #         upload_page = UploadPage(driver)
    #         upload_page.open()
            
    #         files = upload_page.upload_multiple_files(TEST_FILES)
    #         result_text, files_count = upload_page.multiple_files_upload_result
    #         assert all(file in result_text for file in files), 'Uploaded files were not displayed at result area'
    #         assert len(files) == files_count, 'Incorrect uploaded files count at result area'
        

    # class TestDynamicWaits:

    #     def test_element_appears_after_click(self, driver):
    #         wait_page = DynamicWaitsPage(driver)
    #         wait_page.open()

    #         wait_page.click_trigger_button()
    #         element = wait_page.wait_for_delayed_element(2)

    #         assert element, 'Delayed element did not appear in 2 seconds after click'
    #         assert element.text, 'Element text is empty'

    #     def test_element_does_not_appear_without_click(self, driver):
    #         wait_page = DynamicWaitsPage(driver)
    #         wait_page.open()

    #         element = wait_page.wait_for_delayed_element(20)

    #         assert not element, 'Delayed element appeared without clicking the button'

    #     def test_content_appears_after_loading_spinner(self, driver):
    #         wait_page = DynamicWaitsPage(driver)
    #         wait_page.open()

    #         wait_page.click_trigger_spinner_button()
    #         success_message = wait_page.wait_for_loading_success_message()

    #         assert success_message, 'Success message did not appear after spinner disappeared'

    #     def test_success_toast_message(self, driver):
    #         wait_page = DynamicWaitsPage(driver)
    #         wait_page.open()

    #         wait_page.click_success_toast_button()

    #         assert 'Success' in wait_page.toast_message, 'Incorrect success toast message text'

    #     def test_error_toast_message(self, driver):
    #         wait_page = DynamicWaitsPage(driver)
    #         wait_page.open()

    #         wait_page.click_error_toast_button()

    #         assert 'Error' in wait_page.toast_message, 'Incorrect error toast message text'

    #     def test_counter_reached_5(self, driver):
    #         wait_page = DynamicWaitsPage(driver)
    #         wait_page.open()

    #         wait_page.click_start_counter_button()
            
    #         assert wait_page.wait_for_counter_to_reach_five(), 'Counter did not reach 5'

    #     def test_button_becomes_enabled(self, driver):
    #         wait_page = DynamicWaitsPage(driver)
    #         wait_page.open()

    #         assert not wait_page.submit_button_is_enabled, ' Submit button is not disabled on load'

    #         wait_page.click_arm_button()

    #         assert wait_page.submit_button_is_enabled, 'Submit button is disabled after click and wait for 3 seconds'

    #         result = wait_page.click_submit_button_and_get_result()

    #         assert 'Submit clicked' in result, 'Incorrect message after clicking Submit button'


    # class TestTabsWindows:

    #     def test_link_opens_new_tab(self, driver):
    #         tabs_page = TabsWindowsPage(driver)
    #         tabs_page.open()

    #         tabs_before_click = len(tabs_page.opened_tabs)
    #         tabs_page.open_scenario1_link()
    #         tabs_after_click = len(tabs_page.opened_tabs)

    #         assert tabs_after_click == tabs_before_click + 1, 'Clicking a link did not increase tabs amount by 1'

    #     def test_link_matches_new_tab_url(self, driver):
    #         tabs_page = TabsWindowsPage(driver)
    #         tabs_page.open()

    #         expected_url = tabs_page.scenario4_link_url
    #         tabs_page.open_and_switch_to_scenario4_link()
    #         tabs_page.wait_for_page_load()

    #         assert tabs_page.url == expected_url, 'New tab URL does not match expected destination'         

    #     def test_switching_back_restores_context(self, driver):
    #         tabs_page = TabsWindowsPage(driver)
    #         tabs_page.open()

    #         original_url = tabs_page.url
    #         tabs_page.open_and_switch_to_scenario3_link()
    #         tabs_page.go_to_original_tab()

    #         assert tabs_page.url == original_url, 'Switching back to the original tab does not restore context'
    #         assert 'New tab opened' in tabs_page.return_message, 'Current tab return message does not contain expected text'

    #     def test_closing_tab(self, driver):
    #         tabs_page = TabsWindowsPage(driver)
    #         tabs_page.open()

    #         tabs_page.open_and_switch_to_scenario5_link()
    #         tabs_after_click = len(tabs_page.opened_tabs)
    #         tabs_page.tab_close()
    #         final_tabs_count = len(tabs_page.opened_tabs)

    #         assert final_tabs_count == tabs_after_click - 1, 'Closing a tab did not dicrease tabs amount'


    class TestAlertsDialogs:

        def test_open_info_dialog(self, driver):
            dialogs_page = AlertsDialogsPage(driver)
            dialogs_page.open()

            dialog = dialogs_page.open_info_dialog()
            assert dialog, 'Info dialog did not appear'

        def test_info_dialog_title(self, driver):
            dialogs_page = AlertsDialogsPage(driver)
            dialogs_page.open()

            dialogs_page.open_info_dialog()
            assert dialogs_page.info_dialog_title == "Session Notice", 'Wrong info dialog title'

        def test_close_info_dialog(self, driver):
            dialogs_page = AlertsDialogsPage(driver)
            dialogs_page.open()

            dialogs_page.open_info_dialog()
            dialogs_page.close_info_dialog()

            assert dialogs_page.info_dialog_result_message == 'Info dialog dismissed', 'Wrong info dialog result message'

        def test_confirm_action(self, driver):
            dialogs_page = AlertsDialogsPage(driver)
            dialogs_page.open()

            dialog = dialogs_page.open_confirm_dialog()

            assert dialog, 'Confirm dialog did not appear'

            dialogs_page.confirm()

            assert dialogs_page.confirm_dialog_result_message == 'Submission confirmed!', 'Wrong confirm dialog result message'

        def test_delete_account(self, driver):
            dialogs_page = AlertsDialogsPage(driver)
            dialogs_page.open()

            dialogs_page.open_delete_dialog()
            dialogs_page.delete_account()

            assert dialogs_page.delete_dialog_result_message == 'Account deleted!', 'Wrong delete dialog result message'

        def test_close_dialog_pressing_escape(self, driver):
            dialogs_page = AlertsDialogsPage(driver)
            dialogs_page.open()

            dialogs_page.open_keyboard_dialog()
            dialogs_page.escape()

            assert dialogs_page.keyboard_dialog_result_message == 'Dialog closed via Escape key', 'Wrong keyboard dialog result message'

        def test_session_exprired_dismiss(self, driver):
            dialogs_page = AlertsDialogsPage(driver)
            dialogs_page.open()
            target_notif = 'Session Expiring Soon'

            dialog = dialogs_page.open_session_expiring_dialog()

            assert dialog, f'{target_notif} dialog did not appear'
            assert target_notif in dialogs_page.dismiss_dialog_title, 'Wrong dialog opened'
            assert dialogs_page.dismiss_dialog_data_notif_id == 'notif-2', 'Wrong dialog attribute "data-notif-id"'

            dialogs_page.dismiss()

            assert dialogs_page.dismiss_dialog_result_message == f'{target_notif} — notification dismissed', f'Wrong {target_notif} dialog result message'
