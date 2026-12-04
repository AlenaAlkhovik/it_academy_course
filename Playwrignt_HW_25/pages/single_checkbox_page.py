from playwright.sync_api import Page
from pages.base_page import BasePage


class SingleCheckboxPage(BasePage):
    PATH = '/elements/checkbox/single_checkbox'

    def __init__(self, page: Page):
        super().__init__(page)
        self.checkbox = page.get_by_role("checkbox", name="Select me or not")
        self.submit_button = page.get_by_role("button", name="Submit")
        self.result_text = page.locator('#result-text')

    def check_checkbox(self):
        self.checkbox.check()
        return self

    def uncheck_checkbox(self):
        self.checkbox.uncheck()
        return self

    def submit_and_wait_for_reload(self):
        with self.page.expect_navigation():
            self.submit_button.click()
        return self
