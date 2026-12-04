from playwright.sync_api import Page
from pages.base_page import BasePage
from pages.new_tab_page import NewTabPage


class NewTabLinkPage(BasePage):
    PATH = '/elements/new_tab/link'

    def __init__(self, page: Page):
        super().__init__(page)
        self.link = page.get_by_role("link", name="New page will be opened on a new tab")

    def click_link(self):
        with self.page.context.expect_page() as new_tab_info:
            self.link.click()
        new_tab = new_tab_info.value
        return NewTabPage(new_tab)
