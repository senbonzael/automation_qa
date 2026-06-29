from pages.elements_page import FormsPage
from time import sleep

class TestElements:
    
    class TestForms:
        def test_fill_the_form(driver, person):
            forms_page = FormsPage(driver)
            forms_page.open()
            forms_page.fill_all_fields(person)
            forms_page.submit()
            assert forms_page.success_message.is_displayed(), 'No success message after submit'

