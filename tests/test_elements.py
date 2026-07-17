from pages.elements_page import FormsPage, RadioPage, MultiSelectPage, WebTablePage, ButtonsPage, LinksPage, UploadPage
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
        



