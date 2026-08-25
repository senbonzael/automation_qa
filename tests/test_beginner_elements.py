from pages.beginner_elements_page import DropdownPage, InputPage, ModalWindowsPage, RadioPage, ButtonsPage, LinksPage
import pytest

class TestBeginnerElements:

# ДОБАВИТЬ ФИКСТУРЫ СОЗДАНИЯ СТРАНИЦ
# АССЕРТЫ ДОБАВИТЬ НАДО СРОЧНО

    class TestInput:

        @pytest.mark.parametrize('movie', ('Interstellar', 'The Matrix'))
        def test_type_into_field(self, driver, movie):
            input_page = InputPage(driver)
            input_page.open()

            input_page.enter_movie_name(movie)

            assert input_page.movie_field_value == movie

            input_page.click_submit()

            assert movie in input_page.movie_result_message

        @pytest.mark.parametrize('text', ('Endgame', 'Infinity War'))
        def test_add_text_to_prefilled(self, driver, text):
            input_page = InputPage(driver)
            input_page.open()

            prefilled_value = 'Avengers'

            assert input_page.append_result_message == f'Current value: {prefilled_value}'

            input_page.append_text(text)
            input_page.press_tab()

            assert input_page.append_result_message == f'Current value: {prefilled_value}{text}'

        def test_read_field_value(self, driver):
            input_page = InputPage(driver)
            input_page.open()

            input_page.click_read()
            field_value = input_page.read_field_value

            assert input_page.read_result_message == f'Value: {field_value}'

        def test_clear_field(self, driver):
            input_page = InputPage(driver)
            input_page.open()

            assert input_page.clear_field_value

            input_page.click_clear()

            assert not input_page.clear_field_value
            assert 'Field cleared' in input_page.clear_result_message

        def test_disabled_input(self, driver):
            input_page = InputPage(driver)
            input_page.open()

            assert input_page.input_is_disabled

            before_type = input_page.disabled_field_value
            input_page.type_into_disabled_field('test')
            after_type = input_page.disabled_field_value

            assert before_type == after_type

        def test_readonly_input(self, driver):
            input_page = InputPage(driver)
            input_page.open()

            assert input_page.input_is_readonly

            before_type = input_page.readonly_field_value
            input_page.type_into_readonly_field('test')
            after_type = input_page.readonly_field_value

            assert before_type == after_type


    class TestButtons:
    # ПОМЕНЯТЬ ИМЯ СТРАНИЦ НА BUTTON_PAGE

        def test_go_home_button(self, driver):
            button_page = ButtonsPage(driver)
            button_page.open()

            assert  button_page.home_button_label_text == 'Go To Home', 'Incorrect Home button text'

            button_page.click_go_home()
            assert 'Home' in button_page.go_home_result_message, 'Incorrect Go home result message after button click'


        def test_location_button(self, driver):
            button_page = ButtonsPage(driver)
            button_page.open()

            button_page.click_find_location()
            result = button_page.location_result
            actual_position = button_page.location_button_x_and_y

            assert actual_position['x'] == result['x'], 'Incorrect button X possition'
            assert actual_position['y'] == result['y'], 'Incorrect button Y possition'      
            

        def test_button_color(self, driver):
            page = ButtonsPage(driver)
            page.open()

            page.click_find_my_color()

            assert page.color_button_rgb == page.color_result, 'Incorrect button color'
            

        def test_button_size(self, driver):
            page = ButtonsPage(driver)
            page.open()

            page.click_know_size()
            result = page.size_result
            actual_size = page.size_button_h_and_w

            assert actual_size['height'] == result['h'], 'Incorrect button height'
            assert actual_size['width'] == result['w'], 'Incorrect button width'

          
        def test_disabled_button(self, driver):
            page = ButtonsPage(driver)
            page.open() 

            assert page.disabled_button_is_disabled, 'Disabled button is enabled'


        def test_click_and_hold_button(self, driver):
            page = ButtonsPage(driver)
            page.open()

            page.click_and_hold_button(1.5)

            assert page.click_and_hold_result_message == 'Held for 1.5s', 'Button hasn\'t been pressed'


        def test_hold_button_early_release(self, driver):
            page = ButtonsPage(driver)
            page.open()

            page.click_and_hold_button(1)

            assert 'Released too early' in page.click_and_hold_result_message, 'Incorrect result message for early release'


        def test_double_click_button(self, driver):
            page = ButtonsPage(driver)
            page.open()

            page.double_click_button()

            assert page.double_click_result_message == 'Double clicked!', 'Button was not double clicked'


        def test_right_click_button(self, driver):
            page = ButtonsPage(driver)
            page.open()

            page.right_click_button()

            assert page.right_click_result_message == 'Context menu triggered!', 'Right-click button did not open the context action'


        def test_color_button_hover(self, driver):
            page = ButtonsPage(driver)
            page.open()

            before_hover = page.color_button_rgb
            page.hover_on_color_button()
            after_hover = page.color_button_rgb

            assert before_hover != after_hover, 'Color button background wasn\'t changed on hover'


        def test_only_targeted_result_change(self, driver):
            page = ButtonsPage(driver)
            page.open()

            results_before_click = page.all_result_messages
            page.click_go_home()
            results_after_click = page.all_result_messages

            difference = results_after_click.difference(results_before_click)

            assert difference == {page.go_home_result_message}, 'Unrelated results were modified after click' if len(difference)>1 else 'None of the results were modified after click'
            

        def test_results_reset_refresh(self, driver):
            page = ButtonsPage(driver)
            page.open()

            results_start = page.all_result_messages

            page.click_find_location()
            page.click_find_my_color()

            assert results_start != page.all_result_messages, 'None of the results were modified after some clicks'

            page.refresh()

            assert results_start == page.all_result_messages, 'Result states were not reset after a page refresh'


    class TestDropdown:

        def test_select_apple_by_text(self, driver):
            dropdown_page = DropdownPage(driver)
            dropdown_page.open()

            dropdown_page.select_fruit_by_text('Apple')

            assert 'Apple' in dropdown_page.selected_fruit_result


        def test_select_india_by_value(self, driver):
            dropdown_page = DropdownPage(driver)
            dropdown_page.open()

            dropdown_page.select_country_by_value('india')

            assert dropdown_page.selected_country == 'India'


        def test_select_last_language(self, driver):
            dropdown_page = DropdownPage(driver)
            dropdown_page.open()

            last_option = dropdown_page.all_language_options[-1]
            dropdown_page.select_language_by_text(last_option)

            assert last_option in dropdown_page.selected_language_result


        def test_select_multiple_superheroes(self, driver):
            dropdown_page = DropdownPage(driver)
            dropdown_page.open()

            dropdown_page.select_superhero_by_text('Batman')
            dropdown_page.select_superhero_by_text('Aquaman')
            selected = dropdown_page.selected_superheroes

            assert selected
            assert len(selected) == 2


        def test_custom_priority_dropdown(self, driver):
            dropdown_page = DropdownPage(driver)
            dropdown_page.open()

            dropdown_page.open_priority_dropdown()

            assert dropdown_page.priority_listbox_is_visible


        def test_choose_high_priority(self, driver):
            dropdown_page = DropdownPage(driver)
            dropdown_page.open()

            dropdown_page.open_priority_dropdown()
            dropdown_page.choose_priority('High')

            assert 'High' in dropdown_page.selected_priority_result


        def test_city_filters(self, driver):
            dropdown_page = DropdownPage(driver)
            dropdown_page.open()

            dropdown_page.fill_city_combobox('Pun')

            assert 'Pune' in dropdown_page.city_visible_options


    class TestRadio:
 
        def test_check_basic_checkbox(self, driver):
            radio_page = RadioPage(driver)
            radio_page.open()

            radio_page.click_terms_checkbox()

            assert radio_page.terms_are_accepted

            
        def test_uncheck_basic_checkbox(self, driver):
            radio_page = RadioPage(driver)
            radio_page.open()

            radio_page.click_terms_checkbox()
            assert radio_page.terms_are_accepted

            radio_page.click_terms_checkbox()
            assert not radio_page.terms_are_accepted
   
            
        def test_select_radiobutton_from_group(self, driver):
            radio_page = RadioPage(driver)
            radio_page.open()

            radio_page.select_plan_radiobutton('Pro')

            assert radio_page.plan_radiobutton_is_selected('Pro')
            assert not radio_page.plan_radiobutton_is_selected('Starter')
            assert not radio_page.plan_radiobutton_is_selected('Business')

            
        def test_only_one_radiobutton_can_be_selected(self, driver):
            radio_page = RadioPage(driver)
            radio_page.open()

            radio_page.select_plan_radiobutton('Starter')
            assert radio_page.plan_radiobutton_is_selected('Starter')

            radio_page.select_plan_radiobutton('Pro')
            assert radio_page.plan_radiobutton_is_selected('Pro')
            assert not radio_page.plan_radiobutton_is_selected('Starter')
            
            
        def test_check_all_skill_checkboxes(self, driver):
            radio_page = RadioPage(driver)
            radio_page.open()

            radio_page.select_all_skills()

            assert radio_page.all_skills_are_selected

            
        def test_prechecked_checkbox(self, driver):
            radio_page = RadioPage(driver)
            radio_page.open()

            assert radio_page.subscribe_checkbox_is_checked

            
        def test_disabled_checkbox(self, driver):
            radio_page = RadioPage(driver)
            radio_page.open()

            assert radio_page.disabled_checkbox_is_disabled

            
        def test_disabled_radiobutton(self, driver):
            radio_page = RadioPage(driver)
            radio_page.open()

            assert radio_page.disabled_radiobutton_is_disabled


        def test_check_disabled_controls(self, driver):
            radio_page = RadioPage(driver)
            radio_page.open()

            state_before = radio_page.assert_disabled_state()
            radio_page.try_check_disabled_checkbox()
            radio_page.try_check_disabled_radiobutton()
            state_after = radio_page.assert_disabled_state()
            
            assert state_before == state_after

            
    class TestLinks:

        def test_internal_link_page_url(self, driver):
            link_page = LinksPage(driver)
            link_page.open()

            link_url = link_page.about_us_link_url
            link_page.open_about_us_link()
            current_url = link_page.url

            assert current_url == link_url, "Link url doesn\'t match actual url after opening it"


        def test_internal_link_opens_in_same_tab(self, driver):
            link_page = LinksPage(driver)
            link_page.open()

            assert link_page.about_us_link_target != '_blank'

            link_page.open_about_us_link()

            assert len(link_page.opened_tabs) == 1


        def test_external_link_opens_in_new_tab(self, driver):
            link_page = LinksPage(driver)
            link_page.open()

            assert link_page.selenium_course_link_target == '_blank'

            link_url = link_page.selenium_course_link_url
            link_page.open_and_switch_to_selenium_course_link()
            current_url = link_page.url

            assert len(link_page.opened_tabs) == 2
            assert current_url.startswith(link_url)
            

        def test_broken_link_error_status(self, driver):
            link_page = LinksPage(driver)
            link_page.open()

            status_code = link_page.get_broken_link_status_code()

            assert status_code >= 400, "Incorrect broken link status code"

            
        def test_link_anchor(self, driver):
            link_page = LinksPage(driver)
            link_page.open()

            anchor = link_page.anchor_href
            link_page.click_anchor_link()

            assert anchor in link_page.url
        
        @pytest.mark.parametrize('status_code', ( 201, 204, 301, 400, 401, 403, 404))
        def test_status_code_button(self, driver, status_code):
            link_page = LinksPage(driver)
            link_page.open()

            button_text = link_page.click_status_code_button(status_code)
            
            status = link_page.status

            assert status['code'] in button_text, "Incorrect status message code"
            assert status['text'] in button_text, "Incorrect status message text"


    class TestModalWindows:

        def test_open_simple_modal(self, driver):
            modal_page = ModalWindowsPage(driver)
            modal_page.open()

            modal_page.open_simple_modal()

            assert modal_page.simple_modal_is_visible, 'Simple modal wasn\'t opened'
            

        def test_close_simple_modal(self, driver):
            modal_page = ModalWindowsPage(driver)
            modal_page.open()

            modal_page.open_simple_modal()
            modal_page.close_simple_modal()

            assert not modal_page.simple_modal_is_visible, 'Simple modal wasn\'t closed'

            result = modal_page.simple_modal_result_message 
            expected_result = 'Closed'
            
            assert result == expected_result, f'Incorrect Simple modal result message: "{result}" instead of "{expected_result}"'


        def test_modal_from_card(self, driver):
            modal_page = ModalWindowsPage(driver)
            modal_page.open()

            card_header = modal_page.hard_course_card_header
            modal_page.open_hard_course_details()

            assert modal_page.hard_course_modal_is_visible, 'Hard course modal wasn\'t opened'

            modal_header = modal_page.hard_course_modal_header

            assert card_header == modal_header, f'Hard course modal header "{modal_header}" does not match the card text "{card_header}"'


        def test_close_modal_from_card(self, driver):
            modal_page = ModalWindowsPage(driver)
            modal_page.open()

            modal_page.open_hard_course_details()
            modal_page.close_hard_course_modal()

            assert not modal_page.hard_course_modal_is_visible, 'Hard course modal wasn\'t closed'          

            result = modal_page.card_modal_result_message
            expected_result = 'Closed Advanced Course'

            assert result == expected_result, f'Incorrect Hard course modal result message: "{result}" instead of "{expected_result}"'


        def test_confirm_dynamic_id_modal(self, driver):
            modal_page = ModalWindowsPage(driver)
            modal_page.open()

            modal_page.open_dynamic_modal()
            modal_page.confirm_action()

            result = modal_page.dynamic_modal_result_message
            expected_result = 'Confirmed'
            assert result == expected_result, f'Incorrect Dynamic modal result message: "{result}" instead of "{expected_result}"'


        def test_accept_missing_locator_modal(self, driver):
            modal_page = ModalWindowsPage(driver)
            modal_page.open()

            modal_page.open_challenge_modal()
            modal_page.accept_terms()

            result = modal_page.challenge_result_message
            expected_result = 'Accepted'
            assert result == expected_result, f'Incorrect Missing Locator modal result message: "{result}" instead of "{expected_result}"'


        def test_close_modal_by_clicking_outside(self, driver):
            modal_page = ModalWindowsPage(driver)
            modal_page.open()

            modal_page.open_challenge_modal()
            modal_page.click_outside_challenge_modal()

            assert not modal_page.challenge_modal_is_visible, 'Missing Locator modal wasn\'t closed after clicking outside'

