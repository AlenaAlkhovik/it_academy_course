from playwright.sync_api import Page
from pages.base_page import BasePage


class DisabledButtonPage(BasePage):
    PATH = '/elements/button/disabled'

    def __init__(self, page: Page):
        super().__init__(page)
        self.state_dropdown = page.get_by_label("Select state")
        self.submit_button = page.get_by_role("button", name="Submit")
        self.result_text = page.locator('#result-text')

    def submit(self):
        self.submit_button.click()
        return self

    def select_state(self, state: str):
        self.state_dropdown.select_option(state)
        return self
