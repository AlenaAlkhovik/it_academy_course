from playwright.sync_api import Page
from pages.base_page import BasePage


class IFramePage(BasePage):
    PATH = '/elements/iframe/iframe_page'

    def __init__(self, page: Page):
        super().__init__(page)
        self.iframe = page.frame_locator('iframe[src="/elements/iframe/iframe_album"]')
        self.hamburger_button = self.iframe.get_by_role("button", name="Toggle navigation")
        self.about_text = self.iframe.get_by_text(
            'Add some information about the album below, the author, or any other background context.'
        )

    def toggle_menu(self):
        self.hamburger_button.click()
        return self
