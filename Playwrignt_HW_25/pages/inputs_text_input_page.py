from playwright.sync_api import Page
from pages.base_page import BasePage


class InputsTextInputPage(BasePage):
    PATH = '/elements/input/simple'

    def __init__(self, page: Page):
        super().__init__(page)
        self.input_field = page.get_by_role("textbox", name="Text string")
        self.invalid_input_error_message = page.locator('#error_1_id_text_string')
        self.result_text = page.locator('#result-text')

    def enter_text(self, value: str):
        self.input_field.fill(value)
        return self

    def press_enter(self):
        self.input_field.press('Enter')
        return self
