import pytest
from config import TEST_FILES
import allure
from time import sleep

@allure.feature('Intermediate Level Elements')
class TestIntermediateElements:   

    @allure.story('Forms')
    class TestForms:

        @allure.title('FRM_002: Required field errors appear on empty submit')
        def test_required_field_errors(self, forms_page):
            forms_page.submit_all_forms()

            assert len(forms_page.all_alerts) == 12, f'Expected 12 validation alerts, got {len(forms_page.all_alerts)}' 


        @allure.title('FRM_001: Fill all Login form required fields with valid data and login successfully')
        def test_login_form_valid_data(self, forms_page, person):
            forms_page.enter_email(person.email)
            forms_page.enter_password(person.password)
            forms_page.login()
            success_message = forms_page.login_success_message

            assert success_message, 'Login success message was not displayed'
            assert forms_page.entered_email in success_message, f'Expected email "{forms_page.entered_email}" was not included in success message: "{success_message}"'


        @allure.title('FRM_003: Invalid email format shows validation error')
        def test_enter_invalid_email(self, forms_page):
            forms_page.enter_email('notanemail')
            forms_page.login()

            assert 'valid email' in forms_page.email_error, f'Unxpected invalid email error: "{forms_page.email_error}"'


        @allure.title('FRM_009: Reset button clears all login form fields')
        def test_reset_button_clears_login_form(self, forms_page, person):
            forms_page.enter_email(person.email)
            forms_page.enter_password(person.password)
            forms_page.reset_login()

            assert not forms_page.entered_email, f'Email field was not cleared'
            assert not forms_page.entered_password, 'Password field was not cleared'


        @allure.title('FRM_001: Fill all Personal details form required fields with valid data and save successfully')
        def test_details_form_valid_data(self, forms_page, person):
            forms_page.fill_details_form_fields(person)
            forms_page.save_details()
            success_message = forms_page.details_success_message
            full_name = f'{forms_page.entered_first_name} {forms_page.entered_last_name}'

            assert success_message, 'Details form success message was not displayed'
            assert full_name in success_message, f'Entered name "{full_name}" was not included in success message: "{success_message}"'


        @allure.title('FRM_004: Invalid phone number format shows error')
        def test_enter_invalid_phone(self, forms_page):
            forms_page.enter_phone(123)
            forms_page.save_details()

            assert '10 digits' in forms_page.phone_error, f'Expected phone validation error including "10 digits", got: "{forms_page.phone_error}"'


        @allure.title('FRM_001: Fill all Address form required fields with valid data and save successfully')
        def test_address_form_valid_data(self, forms_page, person):
            forms_page.fill_address_form_fields(person)
            forms_page.save_address()
            success_message = forms_page.address_success_message
            address = f'{forms_page.entered_city}, {forms_page.selected_country}' 
            
            assert success_message, 'Address form success message was not displayed'
            assert address in success_message, f'Expected address "{address}" was not included in success message: "{success_message}"'


        @allure.title('FRM_001: Select interests and save successfully')
        def test_interests_form(self, forms_page):
            forms_page.select_random_interests()
            forms_page.save_interests()

            selected = forms_page.selected_interests
            success_message = forms_page.interests_success_message

            assert success_message, 'Interests form success message was not displayed'
            assert all((interest in success_message) for interest in selected), f'Not all selected interests "{selected}" were included in success message: "{success_message}"'

        
        @allure.title('FRM_009: Reset button clears interests')
        def test_reset_button_clears_interests(self, forms_page):
            forms_page.select_random_interests()
            assert len(forms_page.selected_interests) > 0, 'No interests were selected before reset'

            forms_page.reset_interests()
            assert len(forms_page.selected_interests) == 0, 'Interests were not cleared after reset'


        @allure.title('FRM_001: Fill all Account setup form required fields with valid data and submit successfully')
        def test_account_setup_form_valid_data(self, forms_page, person):
            forms_page.enter_account_password(person.password)
            forms_page.enter_account_confirm_password(person.password)
            forms_page.check_agree()
            forms_page.submit()

            assert forms_page.account_setup_success_message, 'Account setup success message was not displayed'


        @allure.title('FRM_005: Password shorter than 6 characters shows validation error')
        def test_enter_too_short_password(self, forms_page):
            forms_page.enter_account_password('abc')
            forms_page.submit()

            assert '6 characters' in forms_page.account_password_error, f'Expected "6 characters" in error message: "{forms_page.account_password_error}"'


        @allure.title('FRM_006: Mismatched passwords show confirm password error')
        def test_enter_mismatched_passwords(self, forms_page):
            forms_page.enter_account_password('secret123')
            forms_page.enter_account_confirm_password('wrong456')
            forms_page.submit()

            assert forms_page.confirm_password_error == 'Passwords do not match.', f'Expected "Passwords do not match." error, got: "{forms_page.confirm_password_error}"'
     

    @allure.story('Data Table')
    class TestDataTable:

            
        @allure.title('DT_001: All 7 column headers are present and correctly labelled')
        def test_column_headers(self, table_page):
            expected_headers = ['SR NO.', 'BOOK NAME', 'BOOK GENRE', 'BOOK AUTHOR', 'BOOK ISBN', 'BOOK PUBLISHED', 'ACTIONS']
            actual_headers = table_page.all_headers

            assert len(expected_headers) == len(actual_headers), f'Expected {len(expected_headers)} column headers, got {len(actual_headers)}'
            assert all(header in actual_headers for header in expected_headers), f'Expected headers: {expected_headers}. Actual headers: {actual_headers}'


        @allure.title('DT_002: Table displays exactly 5 rows on page and 25 total')
        def test_row_count(self, table_page):
            rows_count = table_page.count_rows()
            books_count = table_page.books_count
            assert rows_count == 5, f'Expected 5 visible rows, got {rows_count}'
            assert books_count == 25, f'Expected 25 books in total, got {books_count}'


        @allure.title('DT_003: Cell(2, 2) contains correct book name')
        def test_cell_text(self, table_page):
            cell_value = table_page.cell(2, 2)
            assert cell_value == 'Clean Code', f'Expected cell (2, 2) to contain "Clean Code", got "{cell_value}"'


        @allure.title('DT_004: Find the book and click its "Edit" button')
        def test_edit_button(self, table_page):
            author = 'George Orwell'
            table_page.table_search(author)
            table_page.edit_row(1)

            assert table_page.edit_dialog_is_visible, 'Edit book dialog is not visible'


        @allure.title('DT_005: Table is not empty after initial page load')
        def test_table_load(self, table_page):
            table_page.wait_for_page_load()

            assert table_page.count_rows() > 0, 'Table contains no rows after page load'
            assert table_page.row(1), 'First table row is empty'
            

        @allure.title('DT_013: Clicking page 2 loads the next set of rows')
        def test_pagination(self, table_page):
            table_page.go_to_page(2)
            rows_count = table_page.count_rows()
            cell_value = table_page.cell(1, 1)

            assert rows_count == 5, f'Expected 5 rows on page 2, got {rows_count}'
            assert cell_value == '6', f'Expected cell (1, 1) value to be "6", got "{cell_value}"'
            assert table_page.page_is_current(2), 'Page 2 is not marked as current'


        @allure.title('DT_016: Clicking a sortable column header sorts rows ascending then descending')
        def test_sorting(self, table_page):
            col = 2
            before_sort = table_page.column(col)

            table_page.sort(col)
            sort_1 = table_page.column_sort_type(col)
            assert sort_1 == 'ascending', f'Expected column {col} sort type to be ascending, got "{sort_1}"'
            assert table_page.column(col) == sorted(table_page.column(col)), f'Column {col} is not sorted in ascending order'

            table_page.sort(col)
            sort_2 = table_page.column_sort_type(col)
            assert table_page.column_sort_type(col) == 'descending', f'Expected column {col} sort type to be descending, got "{sort_2}"'

            table_page.sort(col)
            sort_3 = table_page.column_sort_type(col)
            assert sort_3 == 'none', f'Expected column {col} sort type to be none, got "{sort_3}"'
            assert table_page.column(col) == before_sort, f'Column {col} did not return to its original order'


        @allure.title('DT_018: New added book row appears on the last page and persists after reload')
        def test_add_book(self, table_page, book):
            table_page.add_new_book()
            assert table_page.new_book_dialog_is_visible,'New book dialog is not visible'

            table_page.fill_new_book_required_fields(book)
            table_page.save_new_book()
            table_page.go_to_page(table_page.count_pages())

            new_row = table_page.row(table_page.count_rows())
            assert new_row, 'No newly added book row'
            assert book.name in new_row, f'New book "{book.name}" was not found in the new row: "{new_row}"'

            table_page.refresh()
            table_page.go_to_page(table_page.count_pages())
            assert table_page.row(table_page.count_rows()) == new_row, 'Newly added book row changed after page refresh'

   
        @allure.title('DT_020: Edited book updated values are saved and persist after reload')
        def test_edit_book(self, table_page, book):
            row = 2
            table_page.edit_row(row)
            assert table_page.edit_dialog_is_visible, 'Edit book dialog is not visible'

            table_page.edit_book_name(book.name)
            table_page.save_changes()
            new_row = table_page.row(row)
            assert book.name in new_row, f'Updated book name "{book.name}" was not found in row: "{new_row}"'

            table_page.refresh()
            assert table_page.row(row) == new_row, 'Edited book row changed after page refresh'

               
        @allure.title('DT_021: Deleted book no longer appears and row count decreased')
        def test_delete_book(self, table_page):
            book_name = 'Dune'
            table_page.table_search(book_name)
            before_delete = table_page.books_count

            table_page.delete_row(1)
            assert table_page.delete_dialog_is_visible, 'Delete confirmation dialog is not visible'

            table_page.confirm_delete()
            table_page.refresh()
            table_page.table_search(book_name)
            assert table_page.count_rows() == 0, f'Book "{book_name}" is still present after deletion'

            after_delete = table_page.books_count
            assert before_delete - 1 == after_delete, f'Expected total book count to decrease by 1: before={before_delete}, after={after_delete}'


    @allure.story('Alerts & Dialogs')
    class TestAlertsDialogs:

        @allure.title('ALD_001: Trigger button click opens Info dialog')
        def test_open_info_dialog(self, dialogs_page):
            dialog = dialogs_page.open_info_dialog()
            
            assert dialog, 'Info dialog did not appear'


        @allure.title('ALD_002: Info dialog heading matches expected title')
        def test_info_dialog_title(self, dialogs_page):
            dialogs_page.open_info_dialog()
            title = dialogs_page.info_dialog_title
            
            assert title == "Session Notice", f'Expected info dialog title "Session Notice", got "{title}"'


        @allure.title('ALD_003: Close button dismisses info dialog')
        def test_close_info_dialog(self, dialogs_page):
            dialogs_page.open_info_dialog()
            dialogs_page.close_info_dialog()
            result = dialogs_page.info_dialog_result_message

            assert result == 'Info dialog dismissed', f'Expected "Info dialog dismissed" result, got "{result}"'


        @allure.title('ALD_005: Confirm button triggers the expected action and closes Confirm dialog')
        def test_confirm_action(self, dialogs_page):
            dialog = dialogs_page.open_confirm_dialog()

            assert dialog, 'Confirm dialog did not appear' 

            dialogs_page.click_confirm()
            result = dialogs_page.confirm_dialog_result_message

            assert result == 'Submission confirmed!',  f'Expected "Submission confirmed!" result, got "{result}"'


        @allure.title('ALD_006: Delete button triggers the expected action and closes Delete dialog')
        def test_delete_account(self, dialogs_page):
            dialogs_page.open_delete_dialog()
            dialogs_page.click_delete()
            result = dialogs_page.delete_dialog_result_message

            assert result == 'Account deleted!',  f'Expected "Account deleted!" result, got "{result}"'


        @allure.title('ALD_008: Escape key dismisses Keyboard dialog')
        def test_close_dialog_pressing_escape(self, dialogs_page):
            dialogs_page.open_keyboard_dialog()
            dialogs_page.push_escape()
            result = dialogs_page.keyboard_dialog_result_message

            assert result == 'Dialog closed via Escape key',  f'Expected "Dialog closed via Escape key" result, got "{result}"'


        @allure.title('ALD_012: Click on "Dismiss" opens expected notification and confirmation dismisses it')
        def test_session_exprired_dismiss(self, dialogs_page):
            target_notif = 'Session Expiring Soon'
            dialog = dialogs_page.open_session_expiring_dialog()
            title = dialogs_page.dismiss_dialog_title
            notif_id = dialogs_page.dismiss_dialog_data_notif_id

            assert dialog, f'{target_notif} dialog did not appear'
            assert target_notif in title,  f'Expected dialog title to contain "{target_notif}", got title "{title}"'
            assert notif_id == 'notif-2',  f'Expected notif-id to be "notif-2", got "{notif_id}"'

            dialogs_page.click_dismiss()
            result = dialogs_page.dismiss_dialog_result_message

            assert result == f'{target_notif} — notification dismissed', f'Incorrect {target_notif} dialog result message: "{result}"'


    @allure.story('Date Picker')
    class TestDatePicker:

        @allure.title('DP_001: Date can be typed into a native date input')
        def test_basic_date_string_input(self, date_page):
            date_string = '2025-06-15'
            date_page.enter_basic_date(date_string)
            selected = date_page.selected_basic_date

            assert selected == date_string, f'Expected selected date "{date_string}", got "{selected}"'
      
            
        @allure.title('DP_002: Calendar opens on trigger click')
        def test_open_calendar(self, date_page):
            date_page.click_pick_a_date()

            assert date_page.calendar_panel_is_visible, 'Calendar panel is not visible'

            
        @allure.title('DP_003: A specific day can be selected from the calendar')
        def test_select_date_from_calendar(self, date_page):
            date = '2025-07-20'
            date_page.click_pick_a_date()
            date_page.calendar_select_date(date)
            result = date_page.calendar_select_result

            assert date in result,  f'Expected selected date "{date}" in result message, got "{result}" result'

            
        @allure.title('DP_006: Date range start and end inputs accept valid dates')
        def test_date_range_picker(self, date_page):
            date_start = '2025-08-01'
            date_end = '2025-08-15'
            date_page.range_select_start_date(date_start)
            date_page.range_select_end_date(date_end)
            result = date_page.range_select_result

            assert date_start in result, f'Start date "{date_start}" was not found in result message: "{result}"'
            assert date_end in result, f'End date "{date_end}" was not found in result message: "{result}"'

            
        @allure.title('DP_007: Constrained input rejects dates before min')
        def test_input_date_before_min(self, date_page):
            date_before_min = '2025-05-31'
            date_page.book_appointment_select_date(date_before_min)
            result = date_page.book_appointment_select_result

            assert 'Invalid' in result,  f'Expected "Invalid" in result message, got "{result}" result'

            
        @allure.title('DP_008: Constrained input rejects dates after max')
        def test_input_date_after_max(self, date_page):
            date_after_max = '2026-01-01'
            date_page.book_appointment_select_date(date_after_max)
            result = date_page.book_appointment_select_result

            assert 'Invalid' in result,  f'Expected "Invalid" in result message, got "{result}" result'


    @allure.story('Tabs & Windows')
    class TestTabsWindows:

        @allure.title('TW_001: Click on a link opens a new browser tab')
        def test_link_opens_new_tab(self, tabs_page):
            tabs_before_click = len(tabs_page.opened_tabs)
            tabs_page.open_scenario1_link()
            tabs_after_click = len(tabs_page.opened_tabs)

            assert tabs_after_click == tabs_before_click + 1,  f'Expected tab count to increase by 1. Got tabs before click = {tabs_before_click}, after = {tabs_after_click}'


        @allure.title('TW_002: New tab URL matches expected destination')
        def test_link_matches_new_tab_url(self, tabs_page):
            expected_url = tabs_page.scenario4_link_url
            tabs_page.open_and_switch_to_scenario4_link()
            tabs_page.wait_for_page_load()
            current_url = tabs_page.url

            assert current_url == expected_url, f'Expected new tab URL "{expected_url}", got "{current_url}"'         


        @allure.title('TW_004: Switching back to the original tab restores context')
        def test_switching_back_restores_context(self, tabs_page):
            original_url = tabs_page.url
            tabs_page.open_and_switch_to_scenario3_link()
            tabs_page.go_to_original_tab()
            current_url = tabs_page.url
            result = tabs_page.return_message

            assert current_url == original_url, f'Switching back to the original tab does not restore context. Original url: "{original_url}", url after opening link and switching back: "{current_url}"'
            assert 'New tab opened' in result,  f'Expected "New tab opened" in return message, got "{result}"'


        @allure.title('TW_005: Closing a tab reduces the open tab count')
        def test_closing_tab(self, tabs_page):
            tabs_page.open_and_switch_to_scenario5_link()
            tabs_after_click = len(tabs_page.opened_tabs)
            tabs_page.tab_close()
            final_tabs_count = len(tabs_page.opened_tabs)

            assert final_tabs_count == tabs_after_click - 1, f'Expected tab count to decrease by 1, got: before={tabs_after_click}, after={final_tabs_count}'


    @allure.story('Multi-Select')
    class TestMultiSelect:
       
        @allure.title('MS_001: Select a single option from a native multi-select')
        def test_select_single_option(self, multiselect_page):
            option_to_select = 'Playwright'
            multiselect_page.scenario1_select_option(option_to_select)            
            selected_options = multiselect_page.scenario1_selected_options
            
            assert option_to_select in selected_options, f'Option {option_to_select} was not selected'
            assert len(selected_options) == 1, f'Expected 1 selected option, but got {len(selected_options)}'


        @allure.title('MS_002: Select multiple options simultaneously from native multi-select')
        def test_select_multiple_options(self, multiselect_page):
            options_to_select = ['Playwright', 'Cypress']
            multiselect_page.scenario2_select_options(options_to_select)
            selected_options = multiselect_page.scenario2_selected_options

            assert all(option in selected_options for option in options_to_select), f'Not all expected options {options_to_select} were selected. Selected options: {selected_options}'
            assert len(options_to_select) == len(selected_options), f'Expected {len(options_to_select)} selected options, got {len(selected_options)}'


        @allure.title('MS_004: Deselect a specific option while keeping others selected')
        def test_deselect_option(self, multiselect_page):
            option_to_deselect = 'Selenium'
            multiselect_page.scenario3_preselect_all()
            multiselect_page.scenario3_deselect_option(option_to_deselect)

            assert option_to_deselect not in multiselect_page.scenario3_selected_options,  f'Option "{option_to_deselect}" was not deselected'


        @allure.title('MS_006: Open custom checkbox multi-select and select an option')
        def test_custom_checkbox_multiselect(self, multiselect_page):
            multiselect_page.scenario4_open_multiselect()
            assert multiselect_page.scenario4_dropdown_is_visible, 'Custom multiselect dropdown is not visible'

            option_to_select = 'React'
            multiselect_page.scenario4_select_option(option_to_select)
            assert multiselect_page.scenario4_option_is_selected(option_to_select),  f'Option "{option_to_select}" was not selected'


        @allure.title('MS_008: Check all options by clicking "Select All" button')
        def test_select_all_button(self, multiselect_page):
            multiselect_page.scenario5_open_multiselect()
            all_options = multiselect_page.scenario5_options
            multiselect_page.scenario5_select_all()

            assert multiselect_page.scenario5_all_options_are_selected, 'Not all options are selected after clicking Select All'
            assert multiselect_page.scenario5_count == len(all_options), f'Expected {len(all_options)} selected options, but got {multiselect_page.scenario5_count}'


        @allure.title('MS_009: Deselect every option by clicking "Clear All" button')
        def test_clear_all_button(self, multiselect_page):
            multiselect_page.scenario5_open_multiselect()
            multiselect_page.scenario5_select_all()
            multiselect_page.scenario5_clear_all()

            assert multiselect_page.scenario5_no_option_selected, 'Some options are still selected after clicking Clear All'
            assert multiselect_page.scenario5_count == 0,  f'Expected selected count to be 0, but got {multiselect_page.scenario5_count}'


        @allure.title('MS_010: Remove a tag by clicking its close button')
        def test_remove_tag(self, multiselect_page):
            tag_to_remove = 'JavaScript'
            multiselect_page.scenario6_remove_tag(tag_to_remove)

            assert not multiselect_page.scenario6_tag_is_present(tag_to_remove), f'Tag "{tag_to_remove}" is still present'


        @allure.title('MS_011: Filter options in searchable multi-select by typing')
        def test_filter_options_by_typing(self, multiselect_page):
            multiselect_page.scenario7_search('vue') 
            search_result = multiselect_page.scenario7_filtered_options

            assert len(search_result) == 1, f'Expected 1 search result, but got {len(search_result)}'
            assert 'Vue.js' in search_result, f'Expected "Vue.js" in search results, but got {search_result}'


        @allure.title('MS_012: Select a filtered option from searchable multi-select')
        def test_select_filtered_option(self, multiselect_page):
            multiselect_page.scenario7_search('vue')
            search_result = multiselect_page.scenario7_filtered_options
            multiselect_page.scenario7_select_all_filtered_options()
            chosen = multiselect_page.scenario7_chosen

            assert all(option in chosen for option in search_result), f'Not all filtered options were selected: expected={search_result}, chosen={chosen}'


    @allure.story('File Upload')
    class TestUpload:

        @allure.title('FU_001: Upload a single file via native file input')
        def test_upload_single_file(self, upload_page, test_file_txt):
            file_name = upload_page.upload_file_for_scenario(1, test_file_txt)
            result = upload_page.scenario1_upload_result

            assert file_name in result, f'Uploaded file "{file_name}" was not displayed in result: "{result}"'


        @allure.title('FU_002: Upload multiple files via multi-file input')
        def test_upload_multiple_files(self, upload_page):            
            files = upload_page.scenario2_upload_multiple_files(TEST_FILES)
            result_text, files_count = upload_page.scenario2_upload_result

            assert all(file in result_text for file in files), f'Not all uploaded files ({files}) were displayed in result: "{result_text}"'
            assert len(files) == files_count,  f'Incorrect uploaded files count: expected {len(files)}, got {files_count}'
        

        @allure.title('FU_004: File name displayed after selection')
        def test_selected_file_name_display(self, upload_page, test_file_txt):
            file_name = upload_page.upload_file_for_scenario(3, test_file_txt)
            status = upload_page.scenario3_status
            
            assert file_name in status, f'Uploaded file name "{file_name}" was not displayed at status: "{status}"'


        @allure.title('FU_010: File input inside drop zone can be targeted directly')
        def test_direct_input_inside_drop_zone(self, upload_page, test_file_txt):
            file_name = upload_page.upload_file_for_scenario(4, test_file_txt)
            drop_zone_text = upload_page.scenario4_drop_zone_text
            assert file_name in drop_zone_text, f'Uploaded file name "{file_name}" was not displayed in the drop zone area: "{drop_zone_text}"'

 
        @allure.title('FU_006: Upload invalid file type triggers error message')
        def test_type_restricted_input_upload_invalid_file(self, upload_page, test_file_txt):
            upload_page.upload_file_for_scenario(5, test_file_txt)
            error_message = upload_page.scenario5_error_message

            assert error_message, 'Error message was not displayed for an invalid file type'
            assert 'image' in error_message, f'Expected error message to contain "image". Actual error: "{error_message}"'
 
            
        @allure.title('FU_007: Upload file within size limit succeeds')
        def test_upload_file_within_size_limit(self, upload_page):
            upload_page.upload_file_for_scenario(6, TEST_FILES / 'small_image.png')

            assert not upload_page.scenario6_error_message, f'Error message was displayed unexpectedly'
            assert upload_page.scenario6_success_message, 'Success message was not displayed for a valid file'


        @allure.title('FU_008: Upload file exceeding size limit shows error')
        def test_upload_file_beyond_size_limit(self, upload_page):
            upload_page.upload_file_for_scenario(6, TEST_FILES / 'large_image.png')
            error_message = upload_page.scenario6_error_message

            assert error_message, 'Error message was not displayed for invalid file'
            assert '2 MB' in error_message,  f'Expected file size limit error containing "2 MB", got: "{error_message}"'


        @allure.title('FU_011: Custom button triggers file input')
        def test_hidden_input(self, upload_page, test_file_txt):
            file_name = upload_page.upload_file_for_scenario(7, test_file_txt)

            assert file_name in upload_page.scenario7_uploaded_files, f'Uploaded file "{file_name}" was not displayed in upload result'

 
        @allure.title('FU_012: Progress bar appears and reaches 100 on file upload')
        def test_progress_bar(self, upload_page, test_file_txt):
            upload_page.upload_file_for_scenario(8, test_file_txt)
            upload_page.scenario8_click_upload()

            assert upload_page.scenario8_progress_bar_is_visible, 'Progress bar was not displayed after starting the upload'
            assert upload_page.scenario8_wait_progress_to_be_100(), 'Upload progress did not reach 100%'


    @allure.story('iFrames')
    class TestIFrames:

        @allure.title('IFR_001: Fill the name field and submit')
        def test_fill_and_submit(self, iframes_page):
            name = 'Jane'
            iframes_page.go_to_basic_iframe()
            iframes_page.enter_name(name)
            iframes_page.submit_name()
            iframes_page.exit_iframe()
            iframes_page
            result = iframes_page.submit_result_message

            assert 'Submitted' in result, f'Expected "Submitted" in result message, got "{result}" result'
            assert name in result, f'Expected name "{name}" in result message, got "{result}" result'


        @allure.title('IFR_004: Select a dropdown option "{option}"')
        @pytest.mark.parametrize('option', ('Python', 'JavaScript', 'Java', 'C#'))
        def test_select_dropdown_option(self, iframes_page, option):
            iframes_page.go_to_language_prefs_iframe()
            iframes_page.select_dropdown_option(option)
            selected = iframes_page.dropdown_selected_option

            assert selected == option,  f'Expected dropdown selected value "{option}", got "{selected}"'


        @allure.title('IFR_005: Check Agree to the terms checkbox')
        def test_agree_checkbox(self, iframes_page):
            iframes_page.go_to_language_prefs_iframe()
            iframes_page.agree_to_terms()

            assert iframes_page.agreed, 'Agree checkbox was not checked'


        @allure.title('IFR_006: Fill the form and save preferences')
        def test_save_preferences(self, iframes_page):
            iframes_page.go_to_language_prefs_iframe()
            iframes_page.select_dropdown_option('C#')
            selected_option = iframes_page.dropdown_selected_value
            iframes_page.agree_to_terms()
            iframes_page.save_prefs()
            sleep(2)
            iframes_page.exit_iframe()
            result = iframes_page.save_prefs_result_message

            assert selected_option in result,  f'Expected selected option "{selected_option}" in result message, got "{result}" result'
            assert 'agreed' in result, f'Expected "agreed" in result message, got "{result}" result'


        @allure.title('IFR_007, IFR_008: Press the button in iframe {iframe_num}')
        @pytest.mark.parametrize('iframe_num', (1, 2, 3))
        def test_multiple_iframes(self, iframes_page, iframe_num):
            iframes_page.go_to_multi_iframe(iframe_num)
            title = iframes_page.multi_iframe_title
            iframes_page.click_button_in_multi_iframe()
            result = iframes_page.multi_iframe_result_message

            assert title in result, f'Expected iframe title "{title}" in result message, got "{result}" result'


        @allure.title('IFR_009: Fill secret code field in nested iframe and unlock')
        def test_nested_iframe(self, iframes_page):
            secret_code = 'secret'
            iframes_page.open_nested_iframe()
            iframes_page.enter_secret_code(secret_code)
            iframes_page.unlock()
            iframes_page.exit_iframe()
            result = iframes_page.nested_iframe_result

            assert 'unlocked' in result, f'Expected "unlocked" in result message, got "{result}" result'
            assert secret_code in result, f'Expected secret code "{secret_code}" in result message, got "{result}" result'


        @allure.title('IFR_011: Wait for dynamically loaded input, fill reveal code field and reveal secret')
        def test_dynamic_content_iframe(self, iframes_page):
            reveal_code = 'reveal?'
            iframes_page.open_dynamic_iframe()
            iframes_page.wait_for_dynamic_content()
            iframes_page.enter_reveal_code(reveal_code)
            iframes_page.reveal_secret()
            iframes_page.exit_iframe()
            result = iframes_page.dynamic_iframe_result

            assert reveal_code in result, f'Expected reveal code "{reveal_code}" in result message, got "{result}" result'


        @allure.title('IFR_013: Submit form with empty fields triggers errors')
        def test_invalid_form_submit(self, iframes_page):
            iframes_page.open_validation_iframe()
            iframes_page.register()
            errors = iframes_page.errors

            assert errors, 'No validation errors were displayed'
            assert any(('required' in error) for error in errors), f'Expected a required-field error, got: {errors}'


