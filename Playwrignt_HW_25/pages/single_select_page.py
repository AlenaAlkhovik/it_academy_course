from playwright.sync_api import Page
from pages.base_page import BasePage


class SingleSelectPage(BasePage):
    PATH = '/elements/select/single_select'

    def __init__(self, page: Page):
        super().__init__(page)
        self.dropdown = page.get_by_label("Choose language")
        self.submit_button = page.get_by_role("button", name="Submit")
        self.result_text = page.locator('#result-text')
        self.dropdown_invalid = page.locator('#id_choose_language:invalid')

    def select_value(self, value: str):
        self.dropdown.select_option(value)
        return self

    def submit(self):
        self.submit_button.click()
        return self
