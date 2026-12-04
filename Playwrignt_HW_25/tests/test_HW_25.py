from playwright.sync_api import expect

INVALID_INPUT_ERROR = 'Enter a valid string consisting of letters, numbers, underscores or hyphens.'
TEXT_AREA_INPUT = "Text with numbers: 1234567890 and with special symbols: ~!@#$%^&*()_+\\][{}|';/,:\"?<,.//"


# ------------------Input text input-------------------------

def test_input_field_positive(inputs_text_input_page):
    inputs_text_input_page.open()
    inputs_text_input_page.enter_text('Merry_Christmas')
    inputs_text_input_page.press_enter()
    expect(inputs_text_input_page.result_text).to_have_text('Merry_Christmas')


def test_input_field_negative(inputs_text_input_page):
    inputs_text_input_page.open()
    inputs_text_input_page.enter_text('Merry Christmas')
    inputs_text_input_page.press_enter()
    expect(inputs_text_input_page.invalid_input_error_message).to_have_text(INVALID_INPUT_ERROR)
    expect(inputs_text_input_page.result_text).not_to_be_visible()


# ------------------Buttons-------------------------------

def test_button_positive(disabled_button_page):
    disabled_button_page.open()
    disabled_button_page.select_state('Enabled')
    disabled_button_page.submit()
    expect(disabled_button_page.result_text).to_have_text('Submitted')


def test_button_negative(disabled_button_page):
    disabled_button_page.open()
    disabled_button_page.select_state('Enabled')
    expect(disabled_button_page.submit_button).to_be_enabled()
    disabled_button_page.select_state('Disabled')
    expect(disabled_button_page.submit_button).to_be_disabled()


# ------------------Checkboxes-------------------------------

def test_checkbox_positive(single_checkbox_page):
    single_checkbox_page.open()
    single_checkbox_page.check_checkbox()
    single_checkbox_page.submit_and_wait_for_reload()
    expect(single_checkbox_page.result_text).to_have_text('select me or not')


def test_checkbox_negative(single_checkbox_page):
    single_checkbox_page.open()
    single_checkbox_page.check_checkbox()
    single_checkbox_page.uncheck_checkbox()
    single_checkbox_page.submit_and_wait_for_reload()
    expect(single_checkbox_page.result_text).not_to_be_visible()


# ------------------Dropdowns--------------------------

def test_dropdown_positive(single_select_page):
    single_select_page.open()
    single_select_page.select_value('Java')
    single_select_page.submit()
    expect(single_select_page.result_text).to_have_text('Java')


def test_dropdown_negative(single_select_page):
    single_select_page.open()
    single_select_page.select_value('Python')
    single_select_page.select_value('')
    expect(single_select_page.dropdown).to_have_value('')
    single_select_page.submit()
    expect(single_select_page.dropdown_invalid).to_be_visible()
    expect(single_select_page.result_text).not_to_be_visible()


# ------------------New_tab--------------------------

def test_new_tab_positive(new_tab_link_page):
    new_tab_link_page.open()
    new_tab = new_tab_link_page.click_link()
    expect(new_tab.page).to_have_url(new_tab.PATH)
    expect(new_tab.result_text).to_have_text('I am a new page in a new tab')


def test_new_tab_original_page_stays(new_tab_link_page):
    new_tab_link_page.open()
    new_tab_link_page.click_link()
    expect(new_tab_link_page.page).to_have_url(new_tab_link_page.PATH)
    expect(new_tab_link_page.link).to_be_visible()


# ------------------Text_area--------------------------

def test_text_area_positive(text_area_page):
    text_area_page.open()
    text_area_page.enter_text(TEXT_AREA_INPUT)
    text_area_page.submit()
    expect(text_area_page.result_text).to_have_text(TEXT_AREA_INPUT)


def test_text_area_negative(text_area_page):
    text_area_page.open()
    text_area_page.enter_text(TEXT_AREA_INPUT)
    text_area_page.clear_text()
    expect(text_area_page.text_area).to_have_value('')
    text_area_page.submit()
    expect(text_area_page.text_area_invalid).to_be_visible()
    expect(text_area_page.result_text).not_to_be_visible()


# ------------------Alerts--------------------------

def test_prompt_alert_positive(prompt_box_page):
    prompt_box_page.open()
    prompt_box_page.open_prompt_and_accept('Hello World')
    expect(prompt_box_page.result_text).to_have_text('Hello World')
    assert prompt_box_page.dialog_type == 'prompt'
    assert prompt_box_page.dialog_message == 'Please enter some text'


def test_prompt_alert_negative(prompt_box_page):
    prompt_box_page.open()
    prompt_box_page.open_prompt_and_accept()
    expect(prompt_box_page.result_text).to_have_text('You entered nothing')


# ------------------Drag-n-drop--------------------------

def test_drag_image_positive(drag_and_drop_images_page):
    drag_and_drop_images_page.open()
    drag_and_drop_images_page.drag_to_valid_target()
    expect(drag_and_drop_images_page.valid_target).to_contain_text('Dropped!')
    expect(drag_and_drop_images_page.image_in_target).to_be_visible()
    expect(drag_and_drop_images_page.image_in_source).to_have_count(0)
    expect(drag_and_drop_images_page.source_square).not_to_contain_text('Dropped!')


def test_drag_image_negative(drag_and_drop_images_page):
    drag_and_drop_images_page.open()
    drag_and_drop_images_page.drag_to_invalid_target()
    expect(drag_and_drop_images_page.image_in_target).to_have_count(0)
    expect(drag_and_drop_images_page.image_in_source).to_be_visible()
    expect(drag_and_drop_images_page.source_square).not_to_contain_text('Dropped!')
    expect(drag_and_drop_images_page.valid_target).not_to_contain_text('Dropped!')


# ------------------Iframes--------------------------

def test_iframe_positive(iframe_page):
    iframe_page.open()
    expect(iframe_page.hamburger_button).to_have_attribute('aria-expanded', 'false')
    expect(iframe_page.about_text).not_to_be_visible()
    iframe_page.toggle_menu()
    expect(iframe_page.about_text).to_be_visible()
    expect(iframe_page.hamburger_button).to_have_attribute('aria-expanded', 'true')


def test_iframe_negative(iframe_page):
    iframe_page.open()
    iframe_page.toggle_menu()
    expect(iframe_page.about_text).to_be_visible()
    expect(iframe_page.hamburger_button).to_have_attribute('aria-expanded', 'true')
    iframe_page.toggle_menu()
    expect(iframe_page.hamburger_button).to_have_attribute('aria-expanded', 'false')
    expect(iframe_page.about_text).not_to_be_visible()


# ------------------Pop-up--------------------------

def test_popup_positive(popup_modal_page):
    popup_modal_page.open()
    popup_modal_page.launch_popup()
    expect(popup_modal_page.popup).to_be_visible()
    popup_modal_page.check_checkbox()
    popup_modal_page.send()
    expect(popup_modal_page.popup).to_be_hidden()
    expect(popup_modal_page.result_text).to_have_text('select me or not')


def test_popup_negative(popup_modal_page):
    popup_modal_page.open()
    popup_modal_page.launch_popup()
    expect(popup_modal_page.popup).to_be_visible()
    popup_modal_page.check_checkbox()
    popup_modal_page.close()
    expect(popup_modal_page.popup).to_be_hidden()
    expect(popup_modal_page.result_text).not_to_be_visible()
