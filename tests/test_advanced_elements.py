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

        def test(self, driver):
            dragdrop_page = DragAndDropPage(driver)
            dragdrop_page.open()


    class TestShadowDOM:

        def test(self, driver):
            shadow_page = ShadowDOMPage(driver)
            shadow_page.open()


    class TestInfiniteScroll:

        def test(self, driver):
            scroll_page = InfiniteScrollPage(driver)
            scroll_page.open()
        