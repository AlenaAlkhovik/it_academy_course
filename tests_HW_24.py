from playwright.sync_api import Page, expect, Dialog

INPUT_URL = 'https://www.qa-practice.com/elements/input/simple'
BUTTON_URL = 'https://www.qa-practice.com/elements/button/disabled'
CHECKBOX_URL = 'https://www.qa-practice.com/elements/checkbox/single_checkbox'
SELECT_URL = 'https://www.qa-practice.com/elements/select/single_select'
NEW_TAB_LINK_URL = 'https://www.qa-practice.com/elements/new_tab/link'
TEXT_AREA_URL = 'https://www.qa-practice.com/elements/textarea/single'
PROMPT_ALERT_URL = 'https://www.qa-practice.com/elements/alert/prompt'
DRAG_IMAGES_URL = 'https://www.qa-practice.com/elements/dragndrop/images'
IFRAME_URL = 'https://www.qa-practice.com/elements/iframe/iframe_page'
POPUP_URL = 'https://www.qa-practice.com/elements/popup/modal'


# ------------------Input field-------------------------

def test_input_field_positive(page: Page):
    page.goto(INPUT_URL)
    input_field = page.get_by_role("textbox", name="Text string")
    input_field.fill('Merry_Christmas')
    input_field.press('Enter')
    expect(page.locator('#result-text')).to_have_text('Merry_Christmas')


def test_input_field_negative(page: Page):
    page.goto(INPUT_URL)
    input_field = page.get_by_role("textbox", name="Text string")
    input_field.fill('Merry Christmas')
    input_field.press('Enter')
    error_message = page.locator('#error_1_id_text_string')
    expect(error_message).to_have_text('Enter a valid string consisting of letters, numbers, underscores or hyphens.')
    expect(page.locator('#result-text')).not_to_be_visible()


# ------------------Buttons-------------------------------

def test_button_positive(page: Page):
    page.goto(BUTTON_URL)
    page.get_by_label("Select state").select_option('Enabled')
    page.get_by_role("button", name="Submit").click()
    expect(page.locator('#result-text')).to_have_text('Submitted')


def test_button_negative(page: Page):
    page.goto(BUTTON_URL)
    state_dropdown = page.get_by_label("Select state")
    button = page.get_by_role("button", name="Submit")
    state_dropdown.select_option('Enabled')
    expect(button).to_be_enabled()
    state_dropdown.select_option('Disabled')
    expect(button).to_be_disabled()


# ------------------Checkboxes-------------------------------

def test_checkbox_positive(page: Page):
    page.goto(CHECKBOX_URL)
    checkbox = page.get_by_role("checkbox", name="Select me or not")
    checkbox.check()
    page.get_by_role("button", name="Submit").click()
    expect(page.locator('#result-text')).to_have_text('select me or not')


def test_checkbox_negative(page: Page):
    page.goto(CHECKBOX_URL)
    checkbox = page.get_by_role("checkbox", name="Select me or not")
    checkbox.check()
    checkbox.uncheck()
    with page.expect_navigation():
        page.get_by_role("button", name="Submit").click()
    expect(page.locator('#result-text')).not_to_be_visible()


# ------------------Dropdowns--------------------------

def test_dropdown_positive(page: Page):
    page.goto(SELECT_URL)
    dropdown = page.get_by_label("Choose language")
    dropdown.select_option('Java')
    page.get_by_role("button", name="Submit").click()
    expect(page.locator('#result-text')).to_have_text('Java')


def test_dropdown_negative(page: Page):
    page.goto(SELECT_URL)
    dropdown = page.get_by_label("Choose language")
    dropdown.select_option('Python')
    dropdown.select_option('')
    expect(dropdown).to_have_value('')
    page.get_by_role("button", name="Submit").click()
    expect(page.locator('#id_choose_language:invalid')).to_be_visible()
    expect(page.locator('#result-text')).not_to_be_visible()


# ------------------New_tab--------------------------

def test_new_tab_positive(page: Page):
    page.goto(NEW_TAB_LINK_URL)
    link = page.get_by_role("link", name="New page will be opened on a new tab")
    with page.context.expect_page() as new_tab_info:
        link.click()
    new_tab = new_tab_info.value
    expect(new_tab).to_have_url('https://www.qa-practice.com/elements/new_tab/new_page')
    expect(new_tab.locator('#result-text')).to_have_text('I am a new page in a new tab')


def test_new_tab_original_page_stays(page: Page):
    page.goto(NEW_TAB_LINK_URL)
    link = page.get_by_role("link", name="New page will be opened on a new tab")
    with page.context.expect_page():
        link.click()
    expect(page).to_have_url(NEW_TAB_LINK_URL)
    expect(link).to_be_visible()


# ------------------Text_area--------------------------

TEXT_AREA_INPUT = "Text with numbers: 1234567890 and with special symbols: ~!@#$%^&*()_+\\][{}|';/,:\"?<,.//"


def test_text_area_positive(page: Page):
    page.goto(TEXT_AREA_URL)
    text_area = page.get_by_role('textbox', name='Text area')
    text_area.fill(TEXT_AREA_INPUT)
    page.get_by_role('button', name='Submit').click()
    expect(page.locator('#result-text')).to_have_text(TEXT_AREA_INPUT)


def test_text_area_negative(page: Page):
    page.goto(TEXT_AREA_URL)
    text_area = page.get_by_role('textbox', name='Text area')
    text_area.fill(TEXT_AREA_INPUT)
    text_area.clear()
    page.get_by_role('button', name='Submit').click()
    expect(page.locator('#id_text_area:invalid')).to_be_visible()
    expect(page.locator('#result-text')).not_to_be_visible()


# ------------------Alerts--------------------------

def test_prompt_alert_positive(page: Page):
    page.goto(PROMPT_ALERT_URL)
    dialog_info = {}

    def handle_prompt_dialog(dialog: Dialog):
        dialog_info['type'] = dialog.type
        dialog_info['message'] = dialog.message
        dialog.accept('Hello World')

    page.once('dialog', handle_prompt_dialog)
    page.get_by_role('link', name='Click').click()
    expect(page.locator('#result-text')).to_have_text('Hello World')
    assert dialog_info['type'] == 'prompt'
    assert dialog_info['message'] == 'Please enter some text'


def test_prompt_alert_negative(page: Page):
    page.goto(PROMPT_ALERT_URL)

    def handle_prompt_dialog(dialog: Dialog):
        dialog.accept()

    page.once('dialog', handle_prompt_dialog)
    page.get_by_role('link', name='Click').click()
    expect(page.locator('#result-text')).to_have_text('You entered nothing')


# ------------------Drag-n-drop--------------------------

def test_drag_image_positive(page: Page):
    page.goto(DRAG_IMAGES_URL)
    source_square = page.locator('#rect-droppable1')
    image = page.locator('.rect-draggable')
    target = page.locator('#rect-droppable2')
    image.drag_to(target)
    expect(target).to_contain_text('Dropped!')
    expect(target.locator(image)).to_be_visible()
    expect(source_square.locator(image)).to_have_count(0)
    expect(source_square).not_to_contain_text('Dropped!')


def test_drag_image_negative(page: Page):
    page.goto(DRAG_IMAGES_URL)
    source_square = page.locator('#rect-droppable1')
    image = page.locator('.rect-draggable')
    invalid_target = page.get_by_role('heading', name='Drag-n-drop', level=1)
    valid_target = page.locator('#rect-droppable2')
    image.drag_to(invalid_target)
    expect(valid_target.locator(image)).to_have_count(0)
    expect(source_square.locator(image)).to_be_visible()
    expect(source_square).not_to_contain_text('Dropped!')
    expect(valid_target).not_to_contain_text('Dropped!')


# ------------------Iframes--------------------------

def test_iframe_positive(page: Page):
    page.goto(IFRAME_URL)
    iframe = page.frame_locator('iframe[src="/elements/iframe/iframe_album"]')
    about_text = 'Add some information about the album below, the author, or any other background context.'
    button = iframe.get_by_role("button", name="Toggle navigation")
    expect(button).to_have_attribute('aria-expanded', 'false')
    expect(iframe.get_by_text(about_text)).not_to_be_visible()
    button.click()
    expect(iframe.get_by_text(about_text)).to_be_visible()
    expect(button).to_have_attribute('aria-expanded', 'true')


def test_iframe_negative(page: Page):
    page.goto(IFRAME_URL)
    iframe = page.frame_locator('iframe[src="/elements/iframe/iframe_album"]')
    about_text = 'Add some information about the album below, the author, or any other background context.'
    button = iframe.get_by_role("button", name="Toggle navigation")
    button.click()
    expect(iframe.get_by_text(about_text)).to_be_visible()
    expect(button).to_have_attribute('aria-expanded', 'true')
    button.click()
    expect(button).to_have_attribute('aria-expanded', 'false')
    expect(iframe.get_by_text(about_text)).not_to_be_visible()


# ------------------Pop-up--------------------------

def test_popup_positive(page: Page):
    page.goto(POPUP_URL)
    page.get_by_role('button', name='Launch Pop-Up').click()
    popup = page.get_by_role('dialog', name="I am a Pop-Up")
    expect(popup).to_be_visible()
    popup.get_by_role('checkbox', name='Select me or not').check()
    popup.get_by_role('button', name='Send').click()
    expect(popup).to_be_hidden()
    expect(page.locator('#result-text')).to_have_text('select me or not')


def test_popup_negative(page: Page):
    page.goto(POPUP_URL)
    page.get_by_role('button', name='Launch Pop-Up').click()
    popup = page.get_by_role('dialog', name="I am a Pop-Up")
    expect(popup).to_be_visible()
    popup.get_by_role('checkbox', name='Select me or not').check()
    popup.get_by_text('Close').click()
    expect(popup).to_be_hidden()
    expect(page.locator('#result-text')).not_to_be_visible()
