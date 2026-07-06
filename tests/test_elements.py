from pages.elements_page import FormsPage, RadioPage, MultiSelectPage, WebTablePage
from time import sleep
import pytest
from scenarios import RADIO_SCENARIOS

class TestElements:
    
    class TestForms:
        
        def test_fill_the_form(self, driver, person):
            forms_page = FormsPage(driver)
            
            forms_page.open()
            forms_page.fill_all_fields(person)
            forms_page.submit()
            assert forms_page.success_message.is_displayed(),\
                'No success message after submitting fullfilled form'


    class TestMultiSelect:
        def test_selected_checkboxes_output(self, driver):
            multiselect_page = MultiSelectPage(driver)
            multiselect_page.open()
            multiselect_page.select_random_frameworks()

            expected_result = multiselect_page.get_selected_frameworks()
            actual_result = multiselect_page.selected_frameworks_output

            assert expected_result == actual_result,\
                'Selected checkboxes haven\'t been printed in output message'


    class TestRadio:
        
        @pytest.mark.parametrize('scenarios', RADIO_SCENARIOS)
        def test_selecting_radio_deselects_previous(self, driver, scenarios):
            
            scenario_id, first_option, second_option = scenarios
            
            radio_page = RadioPage(driver)
            radio_page.open()

            radio_page.click_radiobutton(scenario_id, first_option)
            assert radio_page.selected_option(scenario_id)==first_option
            radio_page.click_radiobutton(scenario_id, second_option)
            assert radio_page.selected_option(scenario_id)==second_option


    class TestWebTable:

        def test_total_price(self, driver):
            table_page = WebTablePage(driver)
            table_page.open()
            table = table_page.get_table(1)

            total_price = table.footer_cell(2)
            price_list_sum = sum(table.column(2))

            assert total_price == price_list_sum, 'The sum of prices does not match the total amount'

        @pytest.mark.parametrize('name', ('Chatterjee', 'Raj', 'Man'))
        def test_mark_person_as_present(self, driver, name):
            table_page = WebTablePage(driver)
            table_page.open()
            table = table_page.get_table(2)

            row = table.get_row_num_by_value(name)
            column = table.get_column_num_by_header('Present/Absent')

            checkbox = table_page.get_checkbox_in_cell(table.cell(row, column))
            checkbox.click()
            assert checkbox.is_selected()

        @pytest.mark.parametrize('header', ('Dessert (100g)', 'Calories', 'Fat (g)', 'Carbs (g)', 'Protein (g)', 'Cholesterol(mg)'))
        def test_sorting(self, driver, header):
            table_page = WebTablePage(driver)
            table_page.open()
            table = table_page.get_table(3)

            col_num = table.get_column_num_by_header(header)
            
            before_sorting = table.column(col_num)
            table_page.click_header_to_sort(col_num)
            after_sorting = table.column(col_num)
            
            assert after_sorting == sorted(before_sorting), f'Sorting by {header} not working well'

            table_page.click_header_to_sort(col_num)
            after_reverse_sorting = table.column(col_num)
            
            assert after_reverse_sorting == sorted(before_sorting, reverse=True), f'Reverse sorting by {header} not working well'

