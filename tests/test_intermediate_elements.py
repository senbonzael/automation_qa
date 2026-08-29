from pages.intermediate_elements_page import AlertsDialogsPage, DataTablePage, DatePickerPage, FormsPage, IFramesPage, MultiSelectPage, TabsWindowsPage, UploadPage
import pytest
from config import TEST_FILES

class TestIntermediateElements:

# ДОБАВИТЬ ФИКСТУРЫ СОЗДАНИЯ СТРАНИЦ
# АССЕРТЫ ДОБАВИТЬ НАДО СРОЧНО    

    class TestForms:

        
        def test_required_field_errors(self, driver):
            forms_page = FormsPage(driver)
            forms_page.open() 

            forms_page.submit_all_forms()

            assert len(forms_page.all_alerts) == 12


        def test_login_form_valid_data(self, driver, person):
            forms_page = FormsPage(driver)
            forms_page.open() 

            forms_page.enter_email(person.email)
            forms_page.enter_password(person.password)
            forms_page.login()
            success_message = forms_page.login_success_message

            assert success_message
            assert forms_page.entered_email in success_message


        def test_enter_invalid_email(self, driver):
            forms_page = FormsPage(driver)
            forms_page.open()

            forms_page.enter_email('notanemail')
            forms_page.login()

            assert 'valid email' in forms_page.email_error


        def test_reset_button_clears_login_form(self, driver, person):
            forms_page = FormsPage(driver)
            forms_page.open()

            forms_page.enter_email(person.email)
            forms_page.enter_password(person.password)
            forms_page.reset_login()

            assert not forms_page.entered_email
            assert not forms_page.entered_password


        def test_details_form_valid_data(self, driver, person):
            forms_page = FormsPage(driver)
            forms_page.open() 

            forms_page.fill_details_form_fields(person)
            forms_page.save_details()
            success_message = forms_page.details_success_message

            assert success_message
            assert f'{forms_page.entered_first_name} {forms_page.entered_last_name}' in success_message


        def test_enter_invalid_phone(self, driver):
            forms_page = FormsPage(driver)
            forms_page.open()

            forms_page.enter_phone(123)
            forms_page.save_details()

            assert '10 digits' in forms_page.phone_error


        def test_address_form_valid_data(self, driver, person):
            forms_page = FormsPage(driver)
            forms_page.open() 

            forms_page.fill_address_form_fields(person)
            forms_page.save_address()
            success_message = forms_page.address_success_message

            assert success_message
            assert f'{forms_page.entered_city}, {forms_page.selected_country}' in success_message


        def test_interests_form(self, driver):
            forms_page = FormsPage(driver)
            forms_page.open() 

            forms_page.select_random_interests()
            forms_page.save_interests()

            selected = forms_page.selected_interests
            success_message = forms_page.interests_success_message

            assert success_message
            assert all((interest in success_message) for interest in selected)

        
        def test_reset_button_clears_interests(self, driver):
            forms_page = FormsPage(driver)
            forms_page.open()

            forms_page.select_random_interests()
            assert len(forms_page.selected_interests) > 0

            forms_page.reset_interests()
            assert len(forms_page.selected_interests) == 0


        def test_account_setup_form_valid_data(self, driver, person):
            forms_page = FormsPage(driver)
            forms_page.open() 

            forms_page.enter_account_password(person.password)
            forms_page.enter_account_confirm_password(person.password)
            forms_page.check_agree()
            forms_page.submit()

            assert forms_page.account_setup_success_message


        def test_enter_too_short_password(self, driver):
            forms_page = FormsPage(driver)
            forms_page.open()

            forms_page.enter_account_password('abc')
            forms_page.submit()

            assert '6 characters' in forms_page.account_password_error


        def test_enter_mismatched_passwords(self, driver):
            forms_page = FormsPage(driver)
            forms_page.open()

            forms_page.enter_account_password('secret123')
            forms_page.enter_account_confirm_password('wrong456')
            forms_page.submit()

            assert forms_page.confirm_password_error == 'Passwords do not match.'
     

    class TestDataTable:

            
        def test_column_headers(self, driver):
            table_page = DataTablePage(driver)
            table_page.open()

            expected_headers = ['SR NO.', 'BOOK NAME', 'BOOK GENRE', 'BOOK AUTHOR', 'BOOK ISBN', 'BOOK PUBLISHED', 'ACTIONS']
            actual_headers = table_page.all_headers

            assert len(expected_headers) == len(actual_headers)
            assert all(header in actual_headers for header in expected_headers)


        def test_row_count(self, driver):
            table_page = DataTablePage(driver)
            table_page.open()

            assert table_page.count_rows() == 5
            assert table_page.books_count == 25


        def test_cell_text(self, driver):
            table_page = DataTablePage(driver)
            table_page.open()

            assert table_page.cell(2, 2) == 'Clean Code'


        def test_edit_button(self, driver):
            table_page = DataTablePage(driver)
            table_page.open()

            author = 'George Orwell'
            table_page.table_search(author)
            table_page.edit_row(1)

            assert table_page.edit_dialog_is_visible


        def test_table_load(self, driver):
            table_page = DataTablePage(driver)
            table_page.open()

            table_page.wait_for_page_load()

            assert table_page.count_rows() > 0
            assert table_page.row(1)
            

        def test_pagination(self, driver):
            table_page = DataTablePage(driver)
            table_page.open()

            table_page.go_to_page(2)

            assert table_page.count_rows() == 5
            assert table_page.cell(1, 1) == '6'
            assert table_page.page_is_current(2)


        def test_sorting(self, driver):
            table_page = DataTablePage(driver)
            table_page.open()

            col = 2
            before_sort = table_page.column(col)

            table_page.sort(col)
            assert table_page.column_sort_type(col) == 'ascending'
            assert table_page.column(col) == sorted(table_page.column(col))

            table_page.sort(col)
            assert table_page.column_sort_type(col) == 'descending'

            table_page.sort(col)
            assert table_page.column_sort_type(col) == 'none'
            assert table_page.column(col) == before_sort


        def test_add_book(self, driver, book):
            table_page = DataTablePage(driver)
            table_page.open()

            table_page.add_new_book()
            assert table_page.new_book_dialog_is_visible

            table_page.fill_new_book_required_fields(book)
            table_page.save_new_book()
            table_page.go_to_page(table_page.count_pages())

            new_row = table_page.row(table_page.count_rows())
            assert new_row
            assert book.name in new_row

            table_page.refresh()
            table_page.go_to_page(table_page.count_pages())
            assert table_page.row(table_page.count_rows()) == new_row

   
        def test_edit_book(self, driver, book):
            table_page = DataTablePage(driver)
            table_page.open()

            row = 2
            table_page.edit_row(row)
            assert table_page.edit_dialog_is_visible

            table_page.edit_book_name(book.name)
            table_page.save_changes()
            new_row = table_page.row(row)
            assert book.name in new_row

            table_page.refresh()
            assert table_page.row(row) == new_row

               
        def test_delete_book(self, driver):
            table_page = DataTablePage(driver)
            table_page.open()

            book_name = 'Dune'
            table_page.table_search(book_name)
            before_delete = table_page.books_count

            table_page.delete_row(1)
            assert table_page.delete_dialog_is_visible

            table_page.confirm_delete()
            table_page.refresh()
            table_page.table_search(book_name)
            assert table_page.count_rows() == 0

            after_delete = table_page.books_count
            assert before_delete - 1 == after_delete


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
            assert dialogs_page.info_dialog_title == "Session Notice", 'Incorrect info dialog title'

        def test_close_info_dialog(self, driver):
            dialogs_page = AlertsDialogsPage(driver)
            dialogs_page.open()

            dialogs_page.open_info_dialog()
            dialogs_page.close_info_dialog()

            assert dialogs_page.info_dialog_result_message == 'Info dialog dismissed', 'Incorrect info dialog result message'

        def test_confirm_action(self, driver):
            dialogs_page = AlertsDialogsPage(driver)
            dialogs_page.open()

            dialog = dialogs_page.open_confirm_dialog()

            assert dialog, 'Confirm dialog did not appear'

            dialogs_page.confirm()

            assert dialogs_page.confirm_dialog_result_message == 'Submission confirmed!', 'Incorrect confirm dialog result message'

        def test_delete_account(self, driver):
            dialogs_page = AlertsDialogsPage(driver)
            dialogs_page.open()

            dialogs_page.open_delete_dialog()
            dialogs_page.delete_account()

            assert dialogs_page.delete_dialog_result_message == 'Account deleted!', 'Incorrect delete dialog result message'

        def test_close_dialog_pressing_escape(self, driver):
            dialogs_page = AlertsDialogsPage(driver)
            dialogs_page.open()

            dialogs_page.open_keyboard_dialog()
            dialogs_page.escape()

            assert dialogs_page.keyboard_dialog_result_message == 'Dialog closed via Escape key', 'Incorrect keyboard dialog result message'

        def test_session_exprired_dismiss(self, driver):
            dialogs_page = AlertsDialogsPage(driver)
            dialogs_page.open()
            target_notif = 'Session Expiring Soon'

            dialog = dialogs_page.open_session_expiring_dialog()

            assert dialog, f'{target_notif} dialog did not appear'
            assert target_notif in dialogs_page.dismiss_dialog_title, 'Incorrect dialog opened'
            assert dialogs_page.dismiss_dialog_data_notif_id == 'notif-2', 'Incorrect dialog attribute "data-notif-id"'

            dialogs_page.dismiss()

            assert dialogs_page.dismiss_dialog_result_message == f'{target_notif} — notification dismissed', f'Incorrect {target_notif} dialog result message'


    class TestDatePicker:

        def test_basic_date_string_input(self, driver):
            table_page = DatePickerPage(driver)
            table_page.open()

            date_string = '2025-06-15'
            table_page.enter_basic_date(date_string)

            assert table_page.selected_basic_date == date_string
      
            
        def test_open_calendar(self, driver):
            table_page = DatePickerPage(driver)
            table_page.open()

            table_page.click_pick_a_date()

            assert table_page.calendar_panel_is_visible

            
        def test_select_date_from_calendar(self, driver):
            table_page = DatePickerPage(driver)
            table_page.open()

            date = '2025-07-20'
            table_page.click_pick_a_date()
            table_page.calendar_select_date(date)

            assert date in table_page.calendar_select_result

            
        def test_date_range_picker(self, driver):
            table_page = DatePickerPage(driver)
            table_page.open()

            date_start = '2025-08-01'
            date_end = '2025-08-15'
            table_page.range_select_start_date(date_start)
            table_page.range_select_end_date(date_end)

            assert date_start in table_page.range_select_result
            assert date_end in table_page.range_select_result

            
        def test_input_date_before_min(self, driver):
            table_page = DatePickerPage(driver)
            table_page.open()

            date_before_min = '2025-05-31'
            table_page.book_appointment_select_date(date_before_min)

            assert 'Invalid' in table_page.book_appointment_select_result

            
        def test_input_date_after_max(self, driver):
            table_page = DatePickerPage(driver)
            table_page.open()

            date_after_max = '2026-01-01'
            table_page.book_appointment_select_date(date_after_max)

            assert 'Invalid' in table_page.book_appointment_select_result


    class TestTabsWindows:

        def test_link_opens_new_tab(self, driver):
            tabs_page = TabsWindowsPage(driver)
            tabs_page.open()

            tabs_before_click = len(tabs_page.opened_tabs)
            tabs_page.open_scenario1_link()
            tabs_after_click = len(tabs_page.opened_tabs)

            assert tabs_after_click == tabs_before_click + 1, 'Clicking a link did not increase tabs amount by 1'

        def test_link_matches_new_tab_url(self, driver):
            tabs_page = TabsWindowsPage(driver)
            tabs_page.open()

            expected_url = tabs_page.scenario4_link_url
            tabs_page.open_and_switch_to_scenario4_link()
            tabs_page.wait_for_page_load()

            assert tabs_page.url == expected_url, 'New tab URL does not match expected destination'         

        def test_switching_back_restores_context(self, driver):
            tabs_page = TabsWindowsPage(driver)
            tabs_page.open()

            original_url = tabs_page.url
            tabs_page.open_and_switch_to_scenario3_link()
            tabs_page.go_to_original_tab()

            assert tabs_page.url == original_url, 'Switching back to the original tab does not restore context'
            assert 'New tab opened' in tabs_page.return_message, 'Current tab return message does not contain expected text'

        def test_closing_tab(self, driver):
            tabs_page = TabsWindowsPage(driver)
            tabs_page.open()

            tabs_page.open_and_switch_to_scenario5_link()
            tabs_after_click = len(tabs_page.opened_tabs)
            tabs_page.tab_close()
            final_tabs_count = len(tabs_page.opened_tabs)

            assert final_tabs_count == tabs_after_click - 1, 'Closing a tab did not dicrease tabs amount'


    class TestMultiSelect:

       
        def test_select_single_option(self, driver):
            multiselect_page = MultiSelectPage(driver)
            multiselect_page.open()

            option_to_select = 'Playwright'
            multiselect_page.scenario1_select_option(option_to_select)            
            selected_options = multiselect_page.scenario1_selected_options
            
            assert option_to_select in selected_options, f'Option {option_to_select} was not selected'
            assert len(selected_options) == 1, f'Expected 1 selected option, but got {len(selected_options)}'


        def test_select_multiple_options(self, driver):
            multiselect_page = MultiSelectPage(driver)
            multiselect_page.open()

            options_to_select = ['Playwright', 'Cypress']
            multiselect_page.scenario2_select_options(options_to_select)
            selected_options = multiselect_page.scenario2_selected_options

            assert all(option in selected_options for option in options_to_select), f'Not all expected options were selected: {options_to_select}'
            assert len(options_to_select) == len(selected_options), f'Expected {len(options_to_select)} selected options, but got {len(selected_options)}'


        def test_deselect_option(self, driver):
            multiselect_page = MultiSelectPage(driver)
            multiselect_page.open()

            option_to_deselect = 'Selenium'
            multiselect_page.scenario3_preselect_all()
            multiselect_page.scenario3_deselect_option(option_to_deselect)

            assert option_to_deselect not in multiselect_page.scenario3_selected_options,  f'Option "{option_to_deselect}" was not deselected'


        def test_custom_checkbox_multiselect(self, driver):
            multiselect_page = MultiSelectPage(driver)
            multiselect_page.open()

            multiselect_page.scenario4_open_multiselect()
            assert multiselect_page.scenario4_dropdown_is_visible, 'Custom multiselect dropdown is not visible'

            option_to_select = 'React'
            multiselect_page.scenario4_select_option(option_to_select)
            assert multiselect_page.scenario4_option_is_selected(option_to_select),  f'Option "{option_to_select}" was not selected'


        def test_select_all_button(self, driver):
            multiselect_page = MultiSelectPage(driver)
            multiselect_page.open()

            multiselect_page.scenario5_open_multiselect()
            all_options = multiselect_page.scenario5_options
            multiselect_page.scenario5_select_all()

            assert multiselect_page.scenario5_all_options_are_selected, 'Not all options are selected after clicking Select All'
            assert multiselect_page.scenario5_count == len(all_options), f'Expected {len(all_options)} selected options, but got {multiselect_page.scenario5_count}'


        def test_clear_all_button(self, driver):
            multiselect_page = MultiSelectPage(driver)
            multiselect_page.open()

            multiselect_page.scenario5_open_multiselect()
            multiselect_page.scenario5_select_all()
            multiselect_page.scenario5_clear_all()

            assert multiselect_page.scenario5_no_option_selected, 'Some options are still selected after clicking Clear All'
            assert multiselect_page.scenario5_count == 0,  f'Expected selected count to be 0, but got {multiselect_page.scenario5_count}'


        def test_remove_tag(self, driver):
            multiselect_page = MultiSelectPage(driver)
            multiselect_page.open()

            tag_to_remove = 'JavaScript'
            multiselect_page.scenario6_remove_tag(tag_to_remove)

            assert not multiselect_page.scenario6_tag_is_present(tag_to_remove), f'Tag "{tag_to_remove}" is still present'


        def test_filter_options_by_typing(self, driver):
            multiselect_page = MultiSelectPage(driver)
            multiselect_page.open()

            multiselect_page.scenario7_search('vue') 
            search_result = multiselect_page.scenario7_filtered_options

            assert len(search_result) == 1, f'Expected 1 search result, but got {len(search_result)}'
            assert 'Vue.js' in search_result, f'Expected "Vue.js" in search results, but got {search_result}'


        def test_select_filtered_option(self, driver):
            multiselect_page = MultiSelectPage(driver)
            multiselect_page.open()

            multiselect_page.scenario7_search('vue')
            search_result = multiselect_page.scenario7_filtered_options
            multiselect_page.scenario7_select_all_filtered_options()

            assert all(option in multiselect_page.scenario7_chosen for option in search_result),  'Not all filtered options were selected'


    class TestUpload:

        def test_upload_single_file(self, driver, test_file_txt):
            upload_page = UploadPage(driver)
            upload_page.open()

            file_name = upload_page.upload_file_for_scenario(1, test_file_txt)
            result = upload_page.scenario1_upload_result

            assert file_name in result, f'Uploaded file "{file_name}" was not displayed in the result area'


        def test_upload_multiple_files(self, driver):
            upload_page = UploadPage(driver)
            upload_page.open()
            
            files = upload_page.scenario2_upload_multiple_files(TEST_FILES)
            result_text, files_count = upload_page.scenario2_upload_result

            assert all(file in result_text for file in files), f'Not all uploaded files ({files}) were displayed in the result area: "{result_text}"'
            assert len(files) == files_count,  f'Incorrect uploaded files count: expected {len(files)}, got {files_count}'
        

        def test_selected_file_name_display(self, driver, test_file_txt):
            upload_page = UploadPage(driver)
            upload_page.open()

            file_name = upload_page.upload_file_for_scenario(3, test_file_txt)
            
            assert file_name in upload_page.scenario3_status, f'Uploaded file name "{file_name}" was not displayed'


        def test_direct_input_inside_drop_zone(self, driver, test_file_txt):
            upload_page = UploadPage(driver)
            upload_page.open()

            file_name = upload_page.upload_file_for_scenario(4, test_file_txt)

            assert file_name in upload_page.scenario4_drop_zone_text, f'Uploaded file name "{file_name}" was not displayed in the drop zone'

 
        def test_type_restricted_input_upload_invalid_file(self, driver, test_file_txt):
            upload_page = UploadPage(driver)
            upload_page.open()

            upload_page.upload_file_for_scenario(5, test_file_txt)
            error_message = upload_page.scenario5_error_message

            assert error_message, 'Error message was not displayed for an invalid file type'
            assert 'image' in error_message, f'Incorrect error message: "{error_message}"'
 
            
        def test_upload_file_within_size_limit(self, driver):
            upload_page = UploadPage(driver)
            upload_page.open()

            upload_page.upload_file_for_scenario(6, TEST_FILES / 'small_image.png')

            assert not upload_page.scenario6_error_message, f'Unexpected error message was displayed'
            assert upload_page.scenario6_success_message, 'Success message was not displayed for a valid file'


        def test_upload_file_beyond_size_limit(self, driver):
            upload_page = UploadPage(driver)
            upload_page.open()

            upload_page.upload_file_for_scenario(6, TEST_FILES / 'large_image.png')
            error_message = upload_page.scenario6_error_message

            assert error_message, 'Error message was not displayed for invalid file'
            assert '2 MB' in error_message, f'Incorrect error message: {error_message}'


        def test_hidden_input(self, driver, test_file_txt):
            upload_page = UploadPage(driver)
            upload_page.open()

            file_name = upload_page.upload_file_for_scenario(7, test_file_txt)

            assert file_name in upload_page.scenario7_uploaded_files, f'Uploaded file "{file_name}" was not displayed in result message'

 
        def test_progress_bar(self, driver, test_file_txt):
            upload_page = UploadPage(driver)
            upload_page.open()

            upload_page.upload_file_for_scenario(8, test_file_txt)
            upload_page.scenario8_click_upload()

            assert upload_page.scenario8_progress_bar_is_visible, 'Progress bar was not displayed after starting the upload'
            assert upload_page.scenario8_wait_progress_to_be_100(), 'Upload progress did not reach 100%'


    class TestIFrames:

        @pytest.mark.parametrize('name', ('Jane',))
        def test_fill_and_submit(self, driver, name):
            iframes_page = IFramesPage(driver)
            iframes_page.open()

            iframes_page.go_to_basic_iframe()
            iframes_page.enter_the_name(name)
            iframes_page.submit_name()
            iframes_page.exit_iframe()

            assert 'Submitted' in iframes_page.submit_result_message, 'Incorrect submit message'
            assert name in iframes_page.submit_result_message, 'Incorrect name in submit message'

        @pytest.mark.parametrize('option', ('Python', 'JavaScript', 'Java', 'C#'))
        def test_select_dropdown_option(self, driver, option):
            iframes_page = IFramesPage(driver)
            iframes_page.open()

            iframes_page.go_to_language_prefs_iframe()
            iframes_page.select_dropdown_option(option)
            assert iframes_page.dropdown_selected_option == option, 'Incorrect dropdown value after select'

        def test_agree_checkbox(self, driver):
            iframes_page = IFramesPage(driver)
            iframes_page.open()

            iframes_page.go_to_language_prefs_iframe()
            iframes_page.agree_to_terms()
            assert iframes_page.agreed, 'Agree checkbox was not checked'

        def test_save_preferences(self, driver):
            iframes_page = IFramesPage(driver)
            iframes_page.open()

            iframes_page.go_to_language_prefs_iframe()
            iframes_page.select_dropdown_option('C#')
            selected_option = iframes_page.dropdown_selected_value
            iframes_page.agree_to_terms()
            iframes_page.save_prefs()
            iframes_page.exit_iframe()

            assert selected_option in iframes_page.save_prefs_result_message, 'Incorrect selected option in result message'
            assert 'agreed' in iframes_page.save_prefs_result_message, 'No agreed in result message'

        @pytest.mark.parametrize('iframe_num', (1, 2, 3))
        def test_multiple_iframes(self, driver, iframe_num):
            iframes_page = IFramesPage(driver)
            iframes_page.open()

            iframes_page.go_to_multi_iframe(iframe_num)
            title = iframes_page.multi_iframe_title
            iframes_page.click_button_in_multi_iframe()

            assert title in iframes_page.multi_iframe_result_message

        @pytest.mark.parametrize('secret_code', ('secret', ))
        def test_nested_iframe(self, driver, secret_code):
            iframes_page = IFramesPage(driver)
            iframes_page.open()

            iframes_page.open_nested_iframe()
            iframes_page.enter_secret_code(secret_code)
            iframes_page.unlock()
            iframes_page.exit_iframe()

            assert 'unlocked' in iframes_page.nested_iframe_result
            assert secret_code in iframes_page.nested_iframe_result

        @pytest.mark.parametrize('reveal_code', ('reveal?', ))
        def test_dynamic_content_iframe(self, driver, reveal_code):
            iframes_page = IFramesPage(driver)
            iframes_page.open()

            iframes_page.open_dynamic_iframe()
            iframes_page.wait_for_dynamic_content()
            iframes_page.enter_reveal_code(reveal_code)
            iframes_page.reveal_secret()
            iframes_page.exit_iframe()

            assert reveal_code in iframes_page.dynamic_iframe_result

        def test_invalid_form_submit(self, driver):
            iframes_page = IFramesPage(driver)
            iframes_page.open()

            iframes_page.open_validation_iframe()
            iframes_page.register()
            errors = iframes_page.errors

            assert errors
            assert any(('required' in error) for error in errors)


