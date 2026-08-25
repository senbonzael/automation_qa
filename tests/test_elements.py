from pages.elements_page import AlertsDialogsPage, DataTablePage, DatePickerPage, DropdownPage, FormsPage, InputPage, IFramesPage, ModalWindowsPage, RadioPage, MultiSelectPage, TabsWindowsPage, ButtonsPage, LinksPage, UploadPage, DynamicWaitsPage
from time import sleep
import pytest
from config import TEST_FILES

class TestElements:

# ДОБАВИТЬ ФИКСТУРЫ СОЗДАНИЯ СТРАНИЦ
# АССЕРТЫ ДОБАВИТЬ НАДО СРОЧНО    

    # class TestForms:

        
    #     def test_required_field_errors(self, driver):
    #         forms_page = FormsPage(driver)
    #         forms_page.open() 

    #         forms_page.submit_all_forms()

    #         assert len(forms_page.all_alerts) == 12


    #     def test_login_form_valid_data(self, driver, person):
    #         forms_page = FormsPage(driver)
    #         forms_page.open() 

    #         forms_page.enter_email(person.email)
    #         forms_page.enter_password(person.password)
    #         forms_page.login()
    #         success_message = forms_page.login_success_message

    #         assert success_message
    #         assert forms_page.entered_email in success_message


    #     def test_enter_invalid_email(self, driver):
    #         forms_page = FormsPage(driver)
    #         forms_page.open()

    #         forms_page.enter_email('notanemail')
    #         forms_page.login()

    #         assert 'valid email' in forms_page.email_error


    #     def test_reset_button_clears_login_form(self, driver, person):
    #         forms_page = FormsPage(driver)
    #         forms_page.open()

    #         forms_page.enter_email(person.email)
    #         forms_page.enter_password(person.password)
    #         forms_page.reset_login()

    #         assert not forms_page.entered_email
    #         assert not forms_page.entered_password


    #     def test_details_form_valid_data(self, driver, person):
    #         forms_page = FormsPage(driver)
    #         forms_page.open() 

    #         forms_page.fill_details_form_fields(person)
    #         forms_page.save_details()
    #         success_message = forms_page.details_success_message

    #         assert success_message
    #         assert f'{forms_page.entered_first_name} {forms_page.entered_last_name}' in success_message


    #     def test_enter_invalid_phone(self, driver):
    #         forms_page = FormsPage(driver)
    #         forms_page.open()

    #         forms_page.enter_phone(123)
    #         forms_page.save_details()

    #         assert '10 digits' in forms_page.phone_error


    #     def test_address_form_valid_data(self, driver, person):
    #         forms_page = FormsPage(driver)
    #         forms_page.open() 

    #         forms_page.fill_address_form_fields(person)
    #         forms_page.save_address()
    #         success_message = forms_page.address_success_message

    #         assert success_message
    #         assert f'{forms_page.entered_city}, {forms_page.selected_country}' in success_message


    #     def test_interests_form(self, driver):
    #         forms_page = FormsPage(driver)
    #         forms_page.open() 

    #         forms_page.select_random_interests()
    #         forms_page.save_interests()

    #         selected = forms_page.selected_interests
    #         success_message = forms_page.interests_success_message

    #         assert success_message
    #         assert all((interest in success_message) for interest in selected)

        
    #     def test_reset_button_clears_interests(self, driver):
    #         forms_page = FormsPage(driver)
    #         forms_page.open()

    #         forms_page.select_random_interests()
    #         assert len(forms_page.selected_interests) > 0

    #         forms_page.reset_interests()
    #         assert len(forms_page.selected_interests) == 0


    #     def test_account_setup_form_valid_data(self, driver, person):
    #         forms_page = FormsPage(driver)
    #         forms_page.open() 

    #         forms_page.enter_account_password(person.password)
    #         forms_page.enter_account_confirm_password(person.password)
    #         forms_page.check_agree()
    #         forms_page.submit()

    #         assert forms_page.account_setup_success_message


    #     def test_enter_too_short_password(self, driver):
    #         forms_page = FormsPage(driver)
    #         forms_page.open()

    #         forms_page.enter_account_password('abc')
    #         forms_page.submit()

    #         assert '6 characters' in forms_page.account_password_error


    #     def test_enter_mismatched_passwords(self, driver):
    #         forms_page = FormsPage(driver)
    #         forms_page.open()

    #         forms_page.enter_account_password('secret123')
    #         forms_page.enter_account_confirm_password('wrong456')
    #         forms_page.submit()

    #         assert forms_page.confirm_password_error == 'Passwords do not match.'

      
    # class TestMultiSelect:

       
    #     def test_select_single_option(self, driver):
    #         multiselect_page = MultiSelectPage(driver)
    #         multiselect_page.open()

    #         option_to_select = 'Playwright'
    #         multiselect_page.scenario1_select_option(option_to_select)            
    #         selected_options = multiselect_page.scenario1_selected_options
            
    #         assert option_to_select in selected_options
    #         assert len(selected_options) == 1


    #     def test_select_multiple_options(self, driver):
    #         multiselect_page = MultiSelectPage(driver)
    #         multiselect_page.open()

    #         options_to_select = ['Playwright', 'Cypress']
    #         multiselect_page.scenario2_select_options(options_to_select)
    #         selected_options = multiselect_page.scenario2_selected_options

    #         assert all(option in selected_options for option in options_to_select)
    #         assert len(options_to_select) == len(selected_options)


    #     def test_deselect_option(self, driver):
    #         multiselect_page = MultiSelectPage(driver)
    #         multiselect_page.open()

    #         option_to_deselect = 'Selenium'
    #         multiselect_page.scenario3_preselect_all()
    #         multiselect_page.scenario3_deselect_option(option_to_deselect)

    #         assert option_to_deselect not in multiselect_page.scenario3_selected_options


    #     def test_custom_checkbox_multiselect(self, driver):
    #         multiselect_page = MultiSelectPage(driver)
    #         multiselect_page.open()

    #         multiselect_page.scenario4_open_multiselect()
    #         assert multiselect_page.scenario4_dropdown_is_visible

    #         option_to_select = 'React'
    #         multiselect_page.scenario4_select_option(option_to_select)
    #         assert multiselect_page.scenario4_option_is_selected(option_to_select)


    #     def test_select_all_button(self, driver):
    #         multiselect_page = MultiSelectPage(driver)
    #         multiselect_page.open()

    #         multiselect_page.scenario5_open_multiselect()
    #         all_options = multiselect_page.scenario5_options
    #         multiselect_page.scenario5_select_all()

    #         assert multiselect_page.scenario5_all_options_are_selected
    #         assert multiselect_page.scenario5_count == len(all_options)


    #     def test_clear_all_button(self, driver):
    #         multiselect_page = MultiSelectPage(driver)
    #         multiselect_page.open()

    #         multiselect_page.scenario5_open_multiselect()
    #         multiselect_page.scenario5_select_all()
    #         multiselect_page.scenario5_clear_all()

    #         assert multiselect_page.scenario5_no_option_selected
    #         assert multiselect_page.scenario5_count == 0


    #     def test_remove_tag(self, driver):
    #         multiselect_page = MultiSelectPage(driver)
    #         multiselect_page.open()

    #         tag_to_remove = 'JavaScript'
    #         multiselect_page.scenario6_remove_tag(tag_to_remove)

    #         assert not multiselect_page.scenario6_tag_is_present(tag_to_remove)


    #     def test_filter_options_by_typing(self, driver):
    #         multiselect_page = MultiSelectPage(driver)
    #         multiselect_page.open()

    #         multiselect_page.scenario7_search('vue') 
    #         search_result = multiselect_page.scenario7_filtered_options

    #         assert len(search_result) == 1
    #         assert 'Vue.js' in search_result


    #     def test_select_filtered_option(self, driver):
    #         multiselect_page = MultiSelectPage(driver)
    #         multiselect_page.open()

    #         multiselect_page.scenario7_search('vue')
    #         search_result = multiselect_page.scenario7_filtered_options
    #         multiselect_page.scenario7_select_all_filtered_options()

    #         assert all(option in multiselect_page.scenario7_chosen for option in search_result)
            

    # class TestRadio:
 
    #     def test_check_basic_checkbox(self, driver):
    #         radio_page = RadioPage(driver)
    #         radio_page.open()

    #         radio_page.click_terms_checkbox()

    #         assert radio_page.terms_are_accepted

            
    #     def test_uncheck_basic_checkbox(self, driver):
    #         radio_page = RadioPage(driver)
    #         radio_page.open()

    #         radio_page.click_terms_checkbox()
    #         assert radio_page.terms_are_accepted

    #         radio_page.click_terms_checkbox()
    #         assert not radio_page.terms_are_accepted
   
            
    #     def test_select_radiobutton_from_group(self, driver):
    #         radio_page = RadioPage(driver)
    #         radio_page.open()

    #         radio_page.select_plan_radiobutton('Pro')

    #         assert radio_page.plan_radiobutton_is_selected('Pro')
    #         assert not radio_page.plan_radiobutton_is_selected('Starter')
    #         assert not radio_page.plan_radiobutton_is_selected('Business')

            
    #     def test_only_one_radiobutton_can_be_selected(self, driver):
    #         radio_page = RadioPage(driver)
    #         radio_page.open()

    #         radio_page.select_plan_radiobutton('Starter')
    #         assert radio_page.plan_radiobutton_is_selected('Starter')

    #         radio_page.select_plan_radiobutton('Pro')
    #         assert radio_page.plan_radiobutton_is_selected('Pro')
    #         assert not radio_page.plan_radiobutton_is_selected('Starter')
            
            
    #     def test_check_all_skill_checkboxes(self, driver):
    #         radio_page = RadioPage(driver)
    #         radio_page.open()

    #         radio_page.select_all_skills()

    #         assert radio_page.all_skills_are_selected

            
    #     def test_prechecked_checkbox(self, driver):
    #         radio_page = RadioPage(driver)
    #         radio_page.open()

    #         assert radio_page.subscribe_checkbox_is_checked

            
    #     def test_disabled_checkbox(self, driver):
    #         radio_page = RadioPage(driver)
    #         radio_page.open()

    #         assert radio_page.disabled_checkbox_is_disabled

            
    #     def test_disabled_radiobutton(self, driver):
    #         radio_page = RadioPage(driver)
    #         radio_page.open()

    #         assert radio_page.disabled_radiobutton_is_disabled


    #     def test_check_disabled_controls(self, driver):
    #         radio_page = RadioPage(driver)
    #         radio_page.open()

    #         state_before = radio_page.assert_disabled_state()
    #         radio_page.try_check_disabled_checkbox()
    #         radio_page.try_check_disabled_radiobutton()
    #         state_after = radio_page.assert_disabled_state()
            
    #         assert state_before == state_after


    # class TestButtons:
    # # ПОМЕНЯТЬ ИМЯ СТРАНИЦ НА BUTTON_PAGE

    #     def test_go_home_button(self, driver):
    #         button_page = ButtonsPage(driver)
    #         button_page.open()

    #         assert  button_page.home_button_label_text == 'Go To Home', 'Incorrect Home button text'

    #         button_page.click_go_home()
    #         assert 'Home' in button_page.go_home_result_message, 'Incorrect Go home result message after button click'


    #     def test_location_button(self, driver):
    #         button_page = ButtonsPage(driver)
    #         button_page.open()

    #         button_page.click_find_location()
    #         result = button_page.location_result
    #         actual_position = button_page.location_button_x_and_y

    #         assert actual_position['x'] == result['x'], 'Incorrect button X possition'
    #         assert actual_position['y'] == result['y'], 'Incorrect button Y possition'      
            

    #     def test_button_color(self, driver):
    #         page = ButtonsPage(driver)
    #         page.open()

    #         page.click_find_my_color()

    #         assert page.color_button_rgb == page.color_result, 'Incorrect button color'
            

    #     def test_button_size(self, driver):
    #         page = ButtonsPage(driver)
    #         page.open()

    #         page.click_know_size()
    #         result = page.size_result
    #         actual_size = page.size_button_h_and_w

    #         assert actual_size['height'] == result['h'], 'Incorrect button height'
    #         assert actual_size['width'] == result['w'], 'Incorrect button width'

          
    #     def test_disabled_button(self, driver):
    #         page = ButtonsPage(driver)
    #         page.open() 

    #         assert page.disabled_button_is_disabled, 'Disabled button is enabled'


    #     def test_click_and_hold_button(self, driver):
    #         page = ButtonsPage(driver)
    #         page.open()

    #         page.click_and_hold_button(1.5)

    #         assert page.click_and_hold_result_message == 'Held for 1.5s', 'Button hasn\'t been pressed'


    #     def test_hold_button_early_release(self, driver):
    #         page = ButtonsPage(driver)
    #         page.open()

    #         page.click_and_hold_button(1)

    #         assert 'Released too early' in page.click_and_hold_result_message, 'Incorrect result message for early release'


    #     def test_double_click_button(self, driver):
    #         page = ButtonsPage(driver)
    #         page.open()

    #         page.double_click_button()

    #         assert page.double_click_result_message == 'Double clicked!', 'Button was not double clicked'


    #     def test_right_click_button(self, driver):
    #         page = ButtonsPage(driver)
    #         page.open()

    #         page.right_click_button()

    #         assert page.right_click_result_message == 'Context menu triggered!', 'Right-click button did not open the context action'


    #     def test_color_button_hover(self, driver):
    #         page = ButtonsPage(driver)
    #         page.open()

    #         before_hover = page.color_button_rgb
    #         page.hover_on_color_button()
    #         after_hover = page.color_button_rgb

    #         assert before_hover != after_hover, 'Color button background wasn\'t changed on hover'


    #     def test_only_targeted_result_change(self, driver):
    #         page = ButtonsPage(driver)
    #         page.open()

    #         results_before_click = page.all_result_messages
    #         page.click_go_home()
    #         results_after_click = page.all_result_messages

    #         difference = results_after_click.difference(results_before_click)

    #         assert difference == {page.go_home_result_message}, 'Unrelated results were modified after click' if len(difference)>1 else 'None of the results were modified after click'
            

    #     def test_results_reset_refresh(self, driver):
    #         page = ButtonsPage(driver)
    #         page.open()

    #         results_start = page.all_result_messages

    #         page.click_find_location()
    #         page.click_find_my_color()

    #         assert results_start != page.all_result_messages, 'None of the results were modified after some clicks'

    #         page.refresh()

    #         assert results_start == page.all_result_messages, 'Result states were not reset after a page refresh'


    # class TestLinks:

    #     def test_internal_link_page_url(self, driver):
    #         link_page = LinksPage(driver)
    #         link_page.open()

    #         link_url = link_page.about_us_link_url
    #         link_page.open_about_us_link()
    #         current_url = link_page.url

    #         assert current_url == link_url, "Link url doesn\'t match actual url after opening it"


    #     def test_internal_link_opens_in_same_tab(self, driver):
    #         link_page = LinksPage(driver)
    #         link_page.open()

    #         assert link_page.about_us_link_target != '_blank'

    #         link_page.open_about_us_link()

    #         assert len(link_page.opened_tabs) == 1


    #     def test_external_link_opens_in_new_tab(self, driver):
    #         link_page = LinksPage(driver)
    #         link_page.open()

    #         assert link_page.selenium_course_link_target == '_blank'

    #         link_url = link_page.selenium_course_link_url
    #         link_page.open_and_switch_to_selenium_course_link()
    #         current_url = link_page.url

    #         assert len(link_page.opened_tabs) == 2
    #         assert current_url.startswith(link_url)
            

    #     def test_broken_link_error_status(self, driver):
    #         link_page = LinksPage(driver)
    #         link_page.open()

    #         status_code = link_page.get_broken_link_status_code()

    #         assert status_code >= 400, "Incorrect broken link status code"

            
    #     def test_link_anchor(self, driver):
    #         link_page = LinksPage(driver)
    #         link_page.open()

    #         anchor = link_page.anchor_href
    #         link_page.click_anchor_link()

    #         assert anchor in link_page.url
        
    #     @pytest.mark.parametrize('status_code', ( 201, 204, 301, 400, 401, 403, 404))
    #     def test_status_code_button(self, driver, status_code):
    #         link_page = LinksPage(driver)
    #         link_page.open()

    #         button_text = link_page.click_status_code_button(status_code)
            
    #         status = link_page.status

    #         assert status['code'] in button_text, "Incorrect status message code"
    #         assert status['text'] in button_text, "Incorrect status message text"


    class TestUpload:

        def test_upload_single_file(self, driver, test_file_txt):
            upload_page = UploadPage(driver)
            upload_page.open()

            file = upload_page.upload_single_file(test_file_txt)
            result = upload_page.single_file_upload_result

            assert file in result, 'Uploaded file was not displayed at result area'


        def test_upload_multiple_files(self, driver):
            upload_page = UploadPage(driver)
            upload_page.open()
            
            files = upload_page.upload_multiple_files(TEST_FILES)
            result_text, files_count = upload_page.multiple_files_upload_result
            assert all(file in result_text for file in files), 'Uploaded files were not displayed at result area'
            assert len(files) == files_count, 'Incorrect uploaded files count at result area'
        

        def test(self, driver):
            upload_page = UploadPage(driver)
            upload_page.open()
            




#     class TestDynamicWaits:

#         def test_element_appears_after_click(self, driver):
#             wait_page = DynamicWaitsPage(driver)
#             wait_page.open()

#             wait_page.click_trigger_button()
#             element = wait_page.wait_for_delayed_element(2)

#             assert element, 'Delayed element did not appear in 2 seconds after click'
#             assert element.text, 'Element text is empty'

#         def test_element_does_not_appear_without_click(self, driver):
#             wait_page = DynamicWaitsPage(driver)
#             wait_page.open()

#             element = wait_page.wait_for_delayed_element(20)

#             assert not element, 'Delayed element appeared without clicking the button'

#         def test_content_appears_after_loading_spinner(self, driver):
#             wait_page = DynamicWaitsPage(driver)
#             wait_page.open()

#             wait_page.click_trigger_spinner_button()
#             success_message = wait_page.wait_for_loading_success_message()

#             assert success_message, 'Success message did not appear after spinner disappeared'

#         def test_success_toast_message(self, driver):
#             wait_page = DynamicWaitsPage(driver)
#             wait_page.open()

#             wait_page.click_success_toast_button()

#             assert 'Success' in wait_page.toast_message, 'Incorrect success toast message text'

#         def test_error_toast_message(self, driver):
#             wait_page = DynamicWaitsPage(driver)
#             wait_page.open()

#             wait_page.click_error_toast_button()

#             assert 'Error' in wait_page.toast_message, 'Incorrect error toast message text'

#         def test_counter_reached_5(self, driver):
#             wait_page = DynamicWaitsPage(driver)
#             wait_page.open()

#             wait_page.click_start_counter_button()
            
#             assert wait_page.wait_for_counter_to_reach_five(), 'Counter did not reach 5'

#         def test_button_becomes_enabled(self, driver):
#             wait_page = DynamicWaitsPage(driver)
#             wait_page.open()

#             assert not wait_page.submit_button_is_enabled, ' Submit button is not disabled on load'

#             wait_page.click_arm_button()

#             assert wait_page.submit_button_is_enabled, 'Submit button is disabled after click and wait for 3 seconds'

#             result = wait_page.click_submit_button_and_get_result()

#             assert 'Submit clicked' in result, 'Incorrect message after clicking Submit button'


    # class TestTabsWindows:

        # def test_link_opens_new_tab(self, driver):
        #     tabs_page = TabsWindowsPage(driver)
        #     tabs_page.open()

        #     tabs_before_click = len(tabs_page.opened_tabs)
        #     tabs_page.open_scenario1_link()
        #     tabs_after_click = len(tabs_page.opened_tabs)

        #     assert tabs_after_click == tabs_before_click + 1, 'Clicking a link did not increase tabs amount by 1'

        # def test_link_matches_new_tab_url(self, driver):
        #     tabs_page = TabsWindowsPage(driver)
        #     tabs_page.open()

        #     expected_url = tabs_page.scenario4_link_url
        #     tabs_page.open_and_switch_to_scenario4_link()
        #     tabs_page.wait_for_page_load()

        #     assert tabs_page.url == expected_url, 'New tab URL does not match expected destination'         

        # def test_switching_back_restores_context(self, driver):
        #     tabs_page = TabsWindowsPage(driver)
        #     tabs_page.open()

        #     original_url = tabs_page.url
        #     tabs_page.open_and_switch_to_scenario3_link()
        #     tabs_page.go_to_original_tab()

        #     assert tabs_page.url == original_url, 'Switching back to the original tab does not restore context'
        #     assert 'New tab opened' in tabs_page.return_message, 'Current tab return message does not contain expected text'

        # def test_closing_tab(self, driver):
        #     tabs_page = TabsWindowsPage(driver)
        #     tabs_page.open()

        #     tabs_page.open_and_switch_to_scenario5_link()
        #     tabs_after_click = len(tabs_page.opened_tabs)
        #     tabs_page.tab_close()
        #     final_tabs_count = len(tabs_page.opened_tabs)

        #     assert final_tabs_count == tabs_after_click - 1, 'Closing a tab did not dicrease tabs amount'


    # class TestAlertsDialogs:

    #     def test_open_info_dialog(self, driver):
    #         dialogs_page = AlertsDialogsPage(driver)
    #         dialogs_page.open()

    #         dialog = dialogs_page.open_info_dialog()
    #         assert dialog, 'Info dialog did not appear'

    #     def test_info_dialog_title(self, driver):
    #         dialogs_page = AlertsDialogsPage(driver)
    #         dialogs_page.open()

    #         dialogs_page.open_info_dialog()
    #         assert dialogs_page.info_dialog_title == "Session Notice", 'Incorrect info dialog title'

    #     def test_close_info_dialog(self, driver):
    #         dialogs_page = AlertsDialogsPage(driver)
    #         dialogs_page.open()

    #         dialogs_page.open_info_dialog()
    #         dialogs_page.close_info_dialog()

    #         assert dialogs_page.info_dialog_result_message == 'Info dialog dismissed', 'Incorrect info dialog result message'

    #     def test_confirm_action(self, driver):
    #         dialogs_page = AlertsDialogsPage(driver)
    #         dialogs_page.open()

    #         dialog = dialogs_page.open_confirm_dialog()

    #         assert dialog, 'Confirm dialog did not appear'

    #         dialogs_page.confirm()

    #         assert dialogs_page.confirm_dialog_result_message == 'Submission confirmed!', 'Incorrect confirm dialog result message'

    #     def test_delete_account(self, driver):
    #         dialogs_page = AlertsDialogsPage(driver)
    #         dialogs_page.open()

    #         dialogs_page.open_delete_dialog()
    #         dialogs_page.delete_account()

    #         assert dialogs_page.delete_dialog_result_message == 'Account deleted!', 'Incorrect delete dialog result message'

    #     def test_close_dialog_pressing_escape(self, driver):
    #         dialogs_page = AlertsDialogsPage(driver)
    #         dialogs_page.open()

    #         dialogs_page.open_keyboard_dialog()
    #         dialogs_page.escape()

    #         assert dialogs_page.keyboard_dialog_result_message == 'Dialog closed via Escape key', 'Incorrect keyboard dialog result message'

    #     def test_session_exprired_dismiss(self, driver):
    #         dialogs_page = AlertsDialogsPage(driver)
    #         dialogs_page.open()
    #         target_notif = 'Session Expiring Soon'

    #         dialog = dialogs_page.open_session_expiring_dialog()

    #         assert dialog, f'{target_notif} dialog did not appear'
    #         assert target_notif in dialogs_page.dismiss_dialog_title, 'Incorrect dialog opened'
    #         assert dialogs_page.dismiss_dialog_data_notif_id == 'notif-2', 'Incorrect dialog attribute "data-notif-id"'

    #         dialogs_page.dismiss()

    #         assert dialogs_page.dismiss_dialog_result_message == f'{target_notif} — notification dismissed', f'Incorrect {target_notif} dialog result message'


#     class TestIFrames:

#         @pytest.mark.parametrize('name', ('Jane',))
#         def test_fill_and_submit(self, driver, name):
#             iframes_page = IFramesPage(driver)
#             iframes_page.open()

#             iframes_page.go_to_basic_iframe()
#             iframes_page.enter_the_name(name)
#             iframes_page.submit_name()
#             iframes_page.exit_iframe()

#             assert 'Submitted' in iframes_page.submit_result_message, 'Incorrect submit message'
#             assert name in iframes_page.submit_result_message, 'Incorrect name in submit message'

#         @pytest.mark.parametrize('option', ('Python', 'JavaScript', 'Java', 'C#'))
#         def test_select_dropdown_option(self, driver, option):
#             iframes_page = IFramesPage(driver)
#             iframes_page.open()

#             iframes_page.go_to_language_prefs_iframe()
#             iframes_page.select_dropdown_option(option)
#             assert iframes_page.dropdown_selected_option == option, 'Incorrect dropdown value after select'

#         def test_agree_checkbox(self, driver):
#             iframes_page = IFramesPage(driver)
#             iframes_page.open()

#             iframes_page.go_to_language_prefs_iframe()
#             iframes_page.agree_to_terms()
#             assert iframes_page.agreed, 'Agree checkbox was not checked'

#         def test_save_preferences(self, driver):
#             iframes_page = IFramesPage(driver)
#             iframes_page.open()

#             iframes_page.go_to_language_prefs_iframe()
#             iframes_page.select_dropdown_option('C#')
#             selected_option = iframes_page.dropdown_selected_value
#             iframes_page.agree_to_terms()
#             iframes_page.save_prefs()
#             iframes_page.exit_iframe()

#             assert selected_option in iframes_page.save_prefs_result_message, 'Incorrect selected option in result message'
#             assert 'agreed' in iframes_page.save_prefs_result_message, 'No agreed in result message'

#         @pytest.mark.parametrize('iframe_num', (1, 2, 3))
#         def test_multiple_iframes(self, driver, iframe_num):
#             iframes_page = IFramesPage(driver)
#             iframes_page.open()

#             iframes_page.go_to_multi_iframe(iframe_num)
#             title = iframes_page.multi_iframe_title
#             iframes_page.click_button_in_multi_iframe()

#             assert title in iframes_page.multi_iframe_result_message

#         @pytest.mark.parametrize('secret_code', ('secret', ))
#         def test_nested_iframe(self, driver, secret_code):
#             iframes_page = IFramesPage(driver)
#             iframes_page.open()

#             iframes_page.open_nested_iframe()
#             iframes_page.enter_secret_code(secret_code)
#             iframes_page.unlock()
#             iframes_page.exit_iframe()

#             assert 'unlocked' in iframes_page.nested_iframe_result
#             assert secret_code in iframes_page.nested_iframe_result

#         @pytest.mark.parametrize('reveal_code', ('reveal?', ))
#         def test_dynamic_content_iframe(self, driver, reveal_code):
#             iframes_page = IFramesPage(driver)
#             iframes_page.open()

#             iframes_page.open_dynamic_iframe()
#             iframes_page.wait_for_dynamic_content()
#             iframes_page.enter_reveal_code(reveal_code)
#             iframes_page.reveal_secret()
#             iframes_page.exit_iframe()

#             assert reveal_code in iframes_page.dynamic_iframe_result

#         def test_invalid_form_submit(self, driver):
#             iframes_page = IFramesPage(driver)
#             iframes_page.open()

#             iframes_page.open_validation_iframe()
#             iframes_page.register()
#             errors = iframes_page.errors

#             assert errors
#             assert any(('required' in error) for error in errors)
        
# # ДОПИСАТЬ ТЕКСТЫ АССЕРТОВ

#     class TestInput:

#         @pytest.mark.parametrize('movie', ('Interstellar', 'The Matrix'))
#         def test_type_into_field(self, driver, movie):
#             input_page = InputPage(driver)
#             input_page.open()

#             input_page.enter_movie_name(movie)

#             assert input_page.movie_field_value == movie

#             input_page.click_submit()

#             assert movie in input_page.movie_result_message

#         @pytest.mark.parametrize('text', ('Endgame', 'Infinity War'))
#         def test_add_text_to_prefilled(self, driver, text):
#             input_page = InputPage(driver)
#             input_page.open()

#             prefilled_value = 'Avengers'

#             assert input_page.append_result_message == f'Current value: {prefilled_value}'

#             input_page.append_text(text)
#             input_page.press_tab()

#             assert input_page.append_result_message == f'Current value: {prefilled_value}{text}'

#         def test_read_field_value(self, driver):
#             input_page = InputPage(driver)
#             input_page.open()

#             input_page.click_read()
#             field_value = input_page.read_field_value

#             assert input_page.read_result_message == f'Value: {field_value}'

#         def test_clear_field(self, driver):
#             input_page = InputPage(driver)
#             input_page.open()

#             assert input_page.clear_field_value

#             input_page.click_clear()

#             assert not input_page.clear_field_value
#             assert 'Field cleared' in input_page.clear_result_message

#         def test_disabled_input(self, driver):
#             input_page = InputPage(driver)
#             input_page.open()

#             assert input_page.input_is_disabled

#             before_type = input_page.disabled_field_value
#             input_page.type_into_disabled_field('test')
#             after_type = input_page.disabled_field_value

#             assert before_type == after_type

#         def test_readonly_input(self, driver):
#             input_page = InputPage(driver)
#             input_page.open()

#             assert input_page.input_is_readonly

#             before_type = input_page.readonly_field_value
#             input_page.type_into_readonly_field('test')
#             after_type = input_page.readonly_field_value

#             assert before_type == after_type

    
#     class TestDropdown:

#         def test_select_apple_by_text(self, driver):
#             dropdown_page = DropdownPage(driver)
#             dropdown_page.open()

#             dropdown_page.select_fruit_by_text('Apple')

#             assert 'Apple' in dropdown_page.selected_fruit_result


#         def test_select_india_by_value(self, driver):
#             dropdown_page = DropdownPage(driver)
#             dropdown_page.open()

#             dropdown_page.select_country_by_value('india')

#             assert dropdown_page.selected_country == 'India'


#         def test_select_last_language(self, driver):
#             dropdown_page = DropdownPage(driver)
#             dropdown_page.open()

#             last_option = dropdown_page.all_language_options[-1]
#             dropdown_page.select_language_by_text(last_option)

#             assert last_option in dropdown_page.selected_language_result


#         def test_select_multiple_superheroes(self, driver):
#             dropdown_page = DropdownPage(driver)
#             dropdown_page.open()

#             dropdown_page.select_superhero_by_text('Batman')
#             dropdown_page.select_superhero_by_text('Aquaman')
#             selected = dropdown_page.selected_superheroes

#             assert selected
#             assert len(selected) == 2


#         def test_custom_priority_dropdown(self, driver):
#             dropdown_page = DropdownPage(driver)
#             dropdown_page.open()

#             dropdown_page.open_priority_dropdown()

#             assert dropdown_page.priority_listbox_is_visible


#         def test_choose_high_priority(self, driver):
#             dropdown_page = DropdownPage(driver)
#             dropdown_page.open()

#             dropdown_page.open_priority_dropdown()
#             dropdown_page.choose_priority('High')

#             assert 'High' in dropdown_page.selected_priority_result


#         def test_city_filters(self, driver):
#             dropdown_page = DropdownPage(driver)
#             dropdown_page.open()

#             dropdown_page.fill_city_combobox('Pun')

#             assert 'Pune' in dropdown_page.city_visible_options


    # class TestModalWindows:

    #     def test_open_simple_modal(self, driver):
    #         modal_page = ModalWindowsPage(driver)
    #         modal_page.open()

    #         modal_page.open_simple_modal()

    #         assert modal_page.simple_modal_is_visible, 'Simple modal wasn\'t opened'
            

    #     def test_close_simple_modal(self, driver):
    #         modal_page = ModalWindowsPage(driver)
    #         modal_page.open()

    #         modal_page.open_simple_modal()
    #         modal_page.close_simple_modal()

    #         assert not modal_page.simple_modal_is_visible, 'Simple modal wasn\'t closed'

    #         result = modal_page.simple_modal_result_message 
    #         expected_result = 'Closed'
            
    #         assert result == expected_result, f'Incorrect Simple modal result message: "{result}" instead of "{expected_result}"'


    #     def test_modal_from_card(self, driver):
    #         modal_page = ModalWindowsPage(driver)
    #         modal_page.open()

    #         card_header = modal_page.hard_course_card_header
    #         modal_page.open_hard_course_details()

    #         assert modal_page.hard_course_modal_is_visible, 'Hard course modal wasn\'t opened'

    #         modal_header = modal_page.hard_course_modal_header

    #         assert card_header == modal_header, f'Hard course modal header "{modal_header}" does not match the card text "{card_header}"'


    #     def test_close_modal_from_card(self, driver):
    #         modal_page = ModalWindowsPage(driver)
    #         modal_page.open()

    #         modal_page.open_hard_course_details()
    #         modal_page.close_hard_course_modal()

    #         assert not modal_page.hard_course_modal_is_visible, 'Hard course modal wasn\'t closed'          

    #         result = modal_page.card_modal_result_message
    #         expected_result = 'Closed Advanced Course'

    #         assert result == expected_result, f'Incorrect Hard course modal result message: "{result}" instead of "{expected_result}"'


    #     def test_confirm_dynamic_id_modal(self, driver):
    #         modal_page = ModalWindowsPage(driver)
    #         modal_page.open()

    #         modal_page.open_dynamic_modal()
    #         modal_page.confirm_action()

    #         result = modal_page.dynamic_modal_result_message
    #         expected_result = 'Confirmed'
    #         assert result == expected_result, f'Incorrect Dynamic modal result message: "{result}" instead of "{expected_result}"'


    #     def test_accept_missing_locator_modal(self, driver):
    #         modal_page = ModalWindowsPage(driver)
    #         modal_page.open()

    #         modal_page.open_challenge_modal()
    #         modal_page.accept_terms()

    #         result = modal_page.challenge_result_message
    #         expected_result = 'Accepted'
    #         assert result == expected_result, f'Incorrect Missing Locator modal result message: "{result}" instead of "{expected_result}"'


    #     def test_close_modal_by_clicking_outside(self, driver):
    #         modal_page = ModalWindowsPage(driver)
    #         modal_page.open()

    #         modal_page.open_challenge_modal()
    #         modal_page.click_outside_challenge_modal()

    #         assert not modal_page.challenge_modal_is_visible, 'Missing Locator modal wasn\'t closed after clicking outside'


    # class TestDataTable:

            
    #     def test_column_headers(self, driver):
    #         table_page = DataTablePage(driver)
    #         table_page.open()

    #         expected_headers = ['SR NO.', 'BOOK NAME', 'BOOK GENRE', 'BOOK AUTHOR', 'BOOK ISBN', 'BOOK PUBLISHED', 'ACTIONS']
    #         actual_headers = table_page.all_headers

    #         assert len(expected_headers) == len(actual_headers)
    #         assert all(header in actual_headers for header in expected_headers)


    #     def test_row_count(self, driver):
    #         table_page = DataTablePage(driver)
    #         table_page.open()

    #         assert table_page.count_rows() == 5
    #         assert table_page.books_count == 25


    #     def test_cell_text(self, driver):
    #         table_page = DataTablePage(driver)
    #         table_page.open()

    #         assert table_page.cell(2, 2) == 'Clean Code'


    #     def test_edit_button(self, driver):
    #         table_page = DataTablePage(driver)
    #         table_page.open()

    #         author = 'George Orwell'
    #         table_page.table_search(author)
    #         table_page.edit_row(1)

    #         assert table_page.edit_dialog_is_visible


    #     def test_table_load(self, driver):
    #         table_page = DataTablePage(driver)
    #         table_page.open()

    #         table_page.wait_for_page_load()

    #         assert table_page.count_rows() > 0
    #         assert table_page.row(1)
            

    #     def test_pagination(self, driver):
    #         table_page = DataTablePage(driver)
    #         table_page.open()

    #         table_page.go_to_page(2)

    #         assert table_page.count_rows() == 5
    #         assert table_page.cell(1, 1) == '6'
    #         assert table_page.page_is_current(2)


    #     def test_sorting(self, driver):
    #         table_page = DataTablePage(driver)
    #         table_page.open()

    #         col = 2
    #         before_sort = table_page.column(col)

    #         table_page.sort(col)
    #         assert table_page.column_sort_type(col) == 'ascending'
    #         assert table_page.column(col) == sorted(table_page.column(col))

    #         table_page.sort(col)
    #         assert table_page.column_sort_type(col) == 'descending'

    #         table_page.sort(col)
    #         assert table_page.column_sort_type(col) == 'none'
    #         assert table_page.column(col) == before_sort


    #     def test_add_book(self, driver, book):
    #         table_page = DataTablePage(driver)
    #         table_page.open()

    #         table_page.add_new_book()
    #         assert table_page.new_book_dialog_is_visible

    #         table_page.fill_new_book_required_fields(book)
    #         table_page.save_new_book()
    #         table_page.go_to_page(table_page.count_pages())

    #         new_row = table_page.row(table_page.count_rows())
    #         assert new_row
    #         assert book.name in new_row

    #         table_page.refresh()
    #         table_page.go_to_page(table_page.count_pages())
    #         assert table_page.row(table_page.count_rows()) == new_row

   
    #     def test_edit_book(self, driver, book):
    #         table_page = DataTablePage(driver)
    #         table_page.open()

    #         row = 2
    #         table_page.edit_row(row)
    #         assert table_page.edit_dialog_is_visible

    #         table_page.edit_book_name(book.name)
    #         table_page.save_changes()
    #         new_row = table_page.row(row)
    #         assert book.name in new_row

    #         table_page.refresh()
    #         assert table_page.row(row) == new_row

               
    #     def test_delete_book(self, driver):
    #         table_page = DataTablePage(driver)
    #         table_page.open()

    #         book_name = 'Dune'
    #         table_page.table_search(book_name)
    #         before_delete = table_page.books_count

    #         table_page.delete_row(1)
    #         assert table_page.delete_dialog_is_visible

    #         table_page.confirm_delete()
    #         table_page.refresh()
    #         table_page.table_search(book_name)
    #         assert table_page.count_rows() == 0

    #         after_delete = table_page.books_count
    #         assert before_delete - 1 == after_delete


    # class TestDatePicker:

    #     def test_basic_date_string_input(self, driver):
    #         table_page = DatePickerPage(driver)
    #         table_page.open()

    #         date_string = '2025-06-15'
    #         table_page.enter_basic_date(date_string)

    #         assert table_page.selected_basic_date == date_string
      
            
    #     def test_open_calendar(self, driver):
    #         table_page = DatePickerPage(driver)
    #         table_page.open()

    #         table_page.click_pick_a_date()

    #         assert table_page.calendar_panel_is_visible

            
    #     def test_select_date_from_calendar(self, driver):
    #         table_page = DatePickerPage(driver)
    #         table_page.open()

    #         date = '2025-07-20'
    #         table_page.click_pick_a_date()
    #         table_page.calendar_select_date(date)

    #         assert date in table_page.calendar_select_result

            
    #     def test_date_range_picker(self, driver):
    #         table_page = DatePickerPage(driver)
    #         table_page.open()

    #         date_start = '2025-08-01'
    #         date_end = '2025-08-15'
    #         table_page.range_select_start_date(date_start)
    #         table_page.range_select_end_date(date_end)

    #         assert date_start in table_page.range_select_result
    #         assert date_end in table_page.range_select_result

            
    #     def test_input_date_before_min(self, driver):
    #         table_page = DatePickerPage(driver)
    #         table_page.open()

    #         date_before_min = '2025-05-31'
    #         table_page.book_appointment_select_date(date_before_min)

    #         assert 'Invalid' in table_page.book_appointment_select_result

            
    #     def test_input_date_after_max(self, driver):
    #         table_page = DatePickerPage(driver)
    #         table_page.open()

    #         date_after_max = '2026-01-01'
    #         table_page.book_appointment_select_date(date_after_max)

    #         assert 'Invalid' in table_page.book_appointment_select_result





            