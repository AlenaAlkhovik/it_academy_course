from playwright.sync_api import Page
from pages.base_page import BasePage


class NewTabPage(BasePage):
    PATH = '/elements/new_tab/new_page'

    def __init__(self, page: Page):
        super().__init__(page)
        self.result_text = page.locator('#result-text')
