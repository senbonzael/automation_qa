import pytest
import allure

@allure.feature('Beginner Level Elements')
class TestBeginnerElements:


    @allure.story('Input Fields')
    class TestInput:

        @allure.title('INP_001, INP_002: Movie name can be entered and submitted')
        @pytest.mark.parametrize('movie', ('Interstellar', 'The Matrix'))
        def test_type_into_field(self, input_page, movie):
            input_page.enter_movie_name(movie)

            field_value = input_page.movie_field_value
            assert field_value == movie,  f'Expected movie field value "{movie}", got "{field_value}"'

            input_page.click_submit()

            result = input_page.movie_result_message
            assert movie in result,  f'Movie "{movie}" is not included in result message: "{result}"'

        @allure.title('INP_004: Text can be appended to existing content')
        @pytest.mark.parametrize('text', ('Endgame', 'Infinity War'))
        def test_add_text_to_prefilled(self, input_page, text):
            prefilled_value = 'Avengers'

            initial_result = input_page.append_result_message
            assert  initial_result == f'Current value: {prefilled_value}', f'Unexpected initial append result: "{initial_result}"'

            input_page.append_text(text)
            input_page.press_tab()

            result = input_page.append_result_message
            assert result == f'Current value: {prefilled_value}{text}',  f'Expected appended value "{prefilled_value}{text}", got "{result}"'

        @allure.title('INP_006: Current field value can be read')
        def test_read_field_value(self, input_page):
            input_page.click_read()
            field_value = input_page.read_field_value

            result = input_page.read_result_message
            assert result == f'Value: {field_value}',  f'Expected read result "Value: {field_value}", got "{result}"'

        @allure.title('INP_007: A populated field can be cleared')
        def test_clear_field(self, input_page):
            assert input_page.clear_field_value, 'Input field is empty before clearing'

            input_page.click_clear()

            result = input_page.clear_result_message
            assert not input_page.clear_field_value, 'Input field was not cleared'
            assert 'Field cleared' in result, f'Unexpected clear result message: "{result}"'

        @allure.title('INP_008: Disabled input rejects keyboard input')
        def test_disabled_input(self, input_page):
            assert input_page.input_is_disabled, 'Input field is not disabled'

            before_type = input_page.disabled_field_value
            input_page.type_into_disabled_field('test')
            after_type = input_page.disabled_field_value

            assert before_type == after_type, 'Disabled input value changed after typing'

        @allure.title('INP_009: Readonly input cannot be edited')
        def test_readonly_input(self, input_page):
            assert input_page.input_is_readonly, 'Input field is not readonly'

            before_type = input_page.readonly_field_value
            input_page.type_into_readonly_field('test')
            after_type = input_page.readonly_field_value

            assert before_type == after_type, 'Readonly input value changed after typing'


    @allure.story('Buttons')
    class TestButtons:

        @allure.title('BTN_001, BTN_002: Home button displays the correct text and triggers its action')
        def test_go_home_button(self, button_page):
            assert  button_page.home_button_label_text == 'Go To Home', 'Incorrect Home button text'

            button_page.click_go_home()
            result = button_page.go_home_result_message
            assert 'Home' in result, f'"Home" is not included in result message: "{result}" after "Go To Home" button click'


        @allure.title('BTN_003: Location button returns its correct position')
        def test_location_button(self, button_page):
            button_page.click_find_location()
            result = button_page.location_result
            actual_position = button_page.location_button_x_and_y

            assert actual_position['x'] == result['x'], f'Incorrect button X position in result message. Expected {actual_position["x"]} got {result["x"]}'
            assert actual_position['y'] == result['y'], f'Incorrect button Y position in result message. Expected {actual_position["y"]} got {result["y"]}'      
            

        @allure.title('BTN_001: Button color is returned correctly')
        def test_button_color(self, button_page):
            button_page.click_find_my_color()
            result = button_page.color_result
            actual_color = button_page.color_button_rgb
            
            assert result == actual_color, f'Incorrect button color. Expected {actual_color}, got {result}'
            

        @allure.title('BTN_001: Button size is returned correctly')
        def test_button_size(self, button_page):
            button_page.click_know_size()
            result = button_page.size_result
            actual_size = button_page.size_button_h_and_w

            assert actual_size['height'] == result['h'], f'Incorrect button height. Expected {actual_size["height"]}, got {result["h"]}'
            assert actual_size['width'] == result['w'], f'Incorrect button width. Expected {actual_size["width"]}, got {result["w"]}'

          
        @allure.title('BTN_006: Disabled button cannot be clicked')
        def test_disabled_button(self, button_page):
            assert button_page.disabled_button_is_disabled, 'Disabled button is not actually disabled'


        @allure.title('BTN_013: Click-and-hold completes after 1.5 seconds')
        def test_click_and_hold_button(self, button_page):
            button_page.click_and_hold_button(1.5)

            assert button_page.click_and_hold_result_message == 'Held for 1.5s', 'Button hasn\'t been pressed'


        @allure.title('BTN_013: Early button release does not report success')
        def test_hold_button_early_release(self, button_page):
            button_page.click_and_hold_button(1)
            expected_result = 'Released too early'
            actual_result = button_page.click_and_hold_result_message

            assert expected_result in actual_result, f'Incorrect result message for early release: "{actual_result}" instead of "{expected_result}"'


        @allure.title('BTN_004: Double-click button triggers a double-click action')
        def test_double_click_button(self, button_page):
            button_page.double_click_button()
            result = button_page.double_click_result_message

            assert result == 'Double clicked!', f'Button was not double clicked. Got result message: {result}'


        @allure.title('BTN_005: Right-click button opens the context action')
        def test_right_click_button(self, button_page):
            button_page.right_click_button()
            result = button_page.right_click_result_message

            assert result == 'Context menu triggered!', f'Right-click button did not open the context action. Got result message: {result}'


        @allure.title('BTN_011: Button color changes on hover')
        def test_color_button_hover(self, button_page):
            initial_color = button_page.color_button_rgb
            button_page.hover_on_color_button()

            assert button_page.wait_for_button_color_change(initial_color), 'Color button background wasn\'t changed on hover'


        @allure.title('BTN_003: Only the targeted result changes after clicking a button')
        def test_only_targeted_result_change(self, button_page):
            results_before_click = button_page.all_result_messages
            button_page.click_go_home()
            results_after_click = button_page.all_result_messages

            difference = results_after_click.difference(results_before_click)

            assert difference == {button_page.go_home_result_message}, 'Unrelated results were modified after click' if len(difference)>1 else 'None of the results were modified after click'
            

        @allure.title('BTN_012: Result state resets after page refresh')
        def test_results_reset_refresh(self, button_page):
            results_start = button_page.all_result_messages

            button_page.click_find_location()
            button_page.click_find_my_color()

            assert results_start != button_page.all_result_messages, 'None of the results were modified after some clicks'

            button_page.refresh()

            assert results_start == button_page.all_result_messages, 'Result states were not reset after a page refresh'


    @allure.story('Dropdowns')
    class TestDropdown:

        @allure.title('DD_001: Fruit can be selected by visible text')
        def test_select_apple_by_text(self, dropdown_page):
            dropdown_page.select_fruit_by_text('Apple')
            result = dropdown_page.selected_fruit_result

            assert 'Apple' in result,  f'Expected "Apple" in result message, got result "{result}"'


        @allure.title('DD_003: Country can be selected by value')
        def test_select_india_by_value(self, dropdown_page):
            dropdown_page.select_country_by_value('india')
            selected_country = dropdown_page.selected_country

            assert selected_country == 'India',  f'Expected selected country "India", got result "{selected_country}"'


        @allure.title('DD_005: Last programming language option can be selected')
        def test_select_last_language(self, dropdown_page):
            last_option = dropdown_page.all_language_options[-1]
            dropdown_page.select_language_by_text(last_option)
            result = dropdown_page.selected_language_result

            assert last_option in result,  f'Expected "{last_option}" in result message, got result "{result}"'


        @allure.title('DD_007: Multiple superheroes can be selected')
        def test_select_multiple_superheroes(self, dropdown_page):
            dropdown_page.select_superhero_by_text('Batman')
            dropdown_page.select_superhero_by_text('Aquaman')
            selected = dropdown_page.selected_superheroes

            assert selected, 'No superheroes were selected'
            assert len(selected) == 2, f'Expected 2 selected superheroes, got {len(selected)}'


        @allure.title('DD_009: Priority dropdown can be opened')
        def test_custom_priority_dropdown(self, dropdown_page):
            dropdown_page.open_priority_dropdown()

            assert dropdown_page.priority_listbox_is_visible, 'Priority dropdown listbox is not visible'


        @allure.title('DD_010: High priority can be selected')
        def test_choose_high_priority(self, dropdown_page):
            priority_to_choose = 'High'
            dropdown_page.open_priority_dropdown()
            dropdown_page.choose_priority(priority_to_choose)
            result = dropdown_page.selected_priority_result

            assert priority_to_choose in result, f'Expected "{priority_to_choose}" in result message, got result "{result}"'


        @allure.title('DD_012: Search city combobox filters options')
        def test_city_filters(self, dropdown_page):
            dropdown_page.fill_city_combobox('Pun')
            visible_options = dropdown_page.city_visible_options

            assert 'Pune' in visible_options, f'Pune is not available in filtered city options: {visible_options}'


    @allure.story('Radio & Checkbox')
    class TestRadio:
 
        @allure.title('RC_001: Terms checkbox can be checked')
        def test_check_basic_checkbox(self, radio_page):
            radio_page.click_terms_checkbox()

            assert radio_page.terms_are_accepted, 'Terms checkbox is not checked after clicking'

            
        @allure.title('RC_002: Terms checkbox can be unchecked')
        def test_uncheck_basic_checkbox(self, radio_page):
            radio_page.click_terms_checkbox()
            assert radio_page.terms_are_accepted, 'Terms checkbox is not checked after clicking'

            radio_page.click_terms_checkbox()
            assert not radio_page.terms_are_accepted, 'Terms checkbox is still checked after clicking again'
   
            
        @allure.title('RC_003: Radio button can be selected from a group')
        def test_select_radiobutton_from_group(self, radio_page):
            radio_page.select_plan_radiobutton('Pro')

            assert radio_page.plan_radiobutton_is_selected('Pro'), 'Pro radio button is not selected'
            assert not radio_page.plan_radiobutton_is_selected('Starter'), 'Starter radio button is selected unexpectedly'
            assert not radio_page.plan_radiobutton_is_selected('Business'), 'Business radio button is selected unexpectedly'

            
        @allure.title('RC_004: Only one radio in a group can be selected at a time')
        def test_only_one_radiobutton_can_be_selected(self, radio_page):
            radio_page.select_plan_radiobutton('Starter')
            assert radio_page.plan_radiobutton_is_selected('Starter'), 'Starter radio button is not selected'

            radio_page.select_plan_radiobutton('Pro')
            assert radio_page.plan_radiobutton_is_selected('Pro'), 'Pro radio button is not selected'
            assert not radio_page.plan_radiobutton_is_selected('Starter'), 'Starter radio button remained selected after selecting Pro'
            
            
        @allure.title('RC_005: All checkboxes in a group can be checked')
        def test_check_all_skill_checkboxes(self, radio_page):
            radio_page.select_all_skills()

            assert radio_page.all_skills_are_selected, 'Not all skill checkboxes are selected'

            
        @allure.title('RC_006: Subscribe checkbox is checked on page load')
        def test_prechecked_checkbox(self, radio_page):
            assert radio_page.subscribe_checkbox_is_checked, 'Subscribe checkbox is not prechecked'


        @allure.title('RC_007: Disabled checkbox cannot be interacted with')
        def test_check_disabled_checkbox(self, radio_page):
            
            assert radio_page.disabled_checkbox_is_disabled, 'Disabled checkbox is not actually disabled'
            
            state_before = radio_page.get_controls_state()
            radio_page.try_check_disabled_checkbox()
            state_after = radio_page.get_controls_state()
            
            assert state_before == state_after, 'State of disabled controls changed after attempting to check disabled checkbox'
        

        @allure.title('RC_008: Disabled radiobutton cannot be selected')
        def test_check_disabled_radiobutton(self, radio_page):
            
            assert radio_page.disabled_radiobutton_is_disabled, 'Disabled radiobutton is not actually disabled'
            
            state_before = radio_page.get_controls_state()
            radio_page.try_select_disabled_radiobutton()
            state_after = radio_page.get_controls_state()
            
            assert state_before == state_after, 'State of disabled controls changed after attempting to select disabled radiobutton'

            
    @allure.story('Links')
    class TestLinks:

        @allure.title('LNK_001: Internal link navigates to the correct URL on click')
        def test_internal_link_page_url(self, link_page):
            link_url = link_page.about_us_link_url
            link_page.open_about_us_link()
            current_url = link_page.url

            assert current_url == link_url, f"Link {link_url} does not match actual url {current_url} after opening it"


        @allure.title('LNK_004: Internal link opens in the same tab')
        def test_internal_link_opens_in_same_tab(self, link_page):
            assert link_page.about_us_link_target != '_blank', 'Internal link has target="_blank"'

            link_page.open_about_us_link()
            opened_tabs = len(link_page.opened_tabs)

            assert opened_tabs == 1, f'Expected 1 opened tab, got {opened_tabs}'


        @allure.title('LNK_003: External link opens in a new tab')
        def test_external_link_opens_in_new_tab(self, link_page):
            assert link_page.selenium_course_link_target == '_blank', 'External link does not have target="_blank"'

            link_url = link_page.selenium_course_link_url
            link_page.open_and_switch_to_selenium_course_link()
            current_url = link_page.url
            opened_tabs = len(link_page.opened_tabs) 

            assert opened_tabs == 2, f'Expected 2 opened tabs, got {opened_tabs}'
            assert current_url.startswith(link_url),  f'Expected URL to start with "{link_url}", got "{current_url}"'
            

        @allure.title('LNK_005: Broken link returns HTTP error status')
        def test_broken_link_error_status(self, link_page):
            status_code = link_page.get_broken_link_status_code()

            assert status_code >= 400, f"Incorrect broken link status code. Expected >= 400, got {status_code}"

            
        @allure.title('LNK_013: Click on anchor link updates the URL')
        def test_link_anchor(self, link_page):
            anchor = link_page.anchor_href
            link_page.click_anchor_link()
            current_url = link_page.url

            assert anchor in current_url,  f'Anchor "{anchor}" is not included in URL "{current_url}"'
        

        @allure.title('LNK_014: Status code button displays the correct status')
        @pytest.mark.parametrize('status_code', ( 201, 204, 301, 400, 401, 403, 404))
        def test_status_code_button(self, link_page, status_code):
            button_text = link_page.click_status_code_button(status_code)
            
            status = link_page.status

            assert status['code'] in button_text, f'Expected status code "{status["code"]}" in button text "{button_text}"'
            assert status['text'] in button_text, f'Expected status text "{status["text"]}" in button text "{button_text}"'


    @allure.story('Modal Windows')
    class TestModalWindows:

        @allure.title('MDL_001: Simple modal can be opened')
        def test_open_simple_modal(self, modal_page):
            modal_page.open_simple_modal()

            assert modal_page.simple_modal_is_visible, 'Simple modal wasn\'t opened'
            

        @allure.title('MDL_002: Simple modal can be closed')
        def test_close_simple_modal(self, modal_page):
            modal_page.open_simple_modal()
            modal_page.close_simple_modal()

            assert not modal_page.simple_modal_is_visible, 'Simple modal wasn\'t closed'

            result = modal_page.simple_modal_result_message 
            expected_result = 'Closed'
            
            assert result == expected_result, f'Incorrect Simple modal result message: "{result}" instead of "{expected_result}"'


        @allure.title('MDL_003: Course modal can be opened and shows the correct header')
        def test_modal_from_card(self, modal_page):
            card_header = modal_page.hard_course_card_header
            modal_page.open_hard_course_details()

            assert modal_page.hard_course_modal_is_visible, 'Hard course modal wasn\'t opened'

            modal_header = modal_page.hard_course_modal_header

            assert card_header == modal_header, f'Hard course modal header "{modal_header}" does not match the card text "{card_header}"'


        @allure.title('MDL_004: Course modal can be closed')
        def test_close_modal_from_card(self, modal_page):
            modal_page.open_hard_course_details()
            modal_page.close_hard_course_modal()

            assert not modal_page.hard_course_modal_is_visible, 'Hard course modal wasn\'t closed'          

            result = modal_page.card_modal_result_message
            expected_result = 'Closed Advanced Course'

            assert result == expected_result, f'Incorrect Hard course modal result message: "{result}" instead of "{expected_result}"'


        @allure.title('MDL_005: Dynamic ID Modal action can be confirmed')
        def test_confirm_dynamic_id_modal(self, modal_page):
            modal_page.open_dynamic_modal()
            modal_page.confirm_action()

            result = modal_page.dynamic_modal_result_message
            expected_result = 'Confirmed'
            assert result == expected_result, f'Incorrect Dynamic modal result message: "{result}" instead of "{expected_result}"'


        @allure.title('MDL_006: Missing Locator Modal terms can be accepted')
        def test_accept_missing_locator_modal(self, modal_page):
            modal_page.open_challenge_modal()
            modal_page.accept_terms()

            result = modal_page.challenge_result_message
            expected_result = 'Accepted'
            assert result == expected_result, f'Incorrect Missing Locator modal result message: "{result}" instead of "{expected_result}"'


        @allure.title('MDL_008: Modal can be closed by clicking outside')
        def test_close_modal_by_clicking_outside(self, modal_page):
            modal_page.open_challenge_modal()
            modal_page.click_outside_challenge_modal()

            assert not modal_page.challenge_modal_is_visible, 'Missing Locator modal wasn\'t closed after clicking outside'

