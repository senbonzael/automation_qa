from pages.elements_page import FormsPage, RadioPage, MultiSelectPage
from time import sleep

class TestElements:
    
    class TestForms:
        
        def test_fill_the_form(self, driver, person):
            forms_page = FormsPage(driver)
            forms_page.open()
            forms_page.fill_all_fields(person)
            forms_page.submit()
            assert forms_page.success_message.is_displayed(),\
                'No success message after submitting fullfilled form'


    # class TestRadio:
    #     def test_selecting_radio_deselects_previous(self, driver):
    #         radio_page = RadioPage(driver)
    #         radio_page.open()
            
    class TestMultiSelect:
        def test_selected_checkboxes_output(self, driver):
            multiselect_page = MultiSelectPage(driver)
            multiselect_page.open()
            multiselect_page.select_random_frameworks()

            expected_result = multiselect_page.get_selected_frameworks()
            actual_result = multiselect_page.selected_frameworks_output

            assert expected_result == actual_result,\
                'Selected checkboxes haven\'t been printed in output message'
