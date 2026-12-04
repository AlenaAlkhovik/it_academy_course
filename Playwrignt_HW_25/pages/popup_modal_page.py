from playwright.sync_api import Page
from pages.base_page import BasePage


class PopupModalPage(BasePage):
    PATH = '/elements/popup/modal'

    def __init__(self, page: Page):
        super().__init__(page)
        self.launch_popup_button = page.get_by_role('button', name='Launch Pop-Up')
        self.popup = page.get_by_role('dialog', name="I am a Pop-Up")
        self.checkbox = self.popup.get_by_role('checkbox', name='Select me or not')
        self.send_button = self.popup.get_by_role('button', name='Send')
        self.result_text = page.locator('#result-text')
        self.close_button = self.popup.get_by_text('Close')

    def launch_popup(self):
        self.launch_popup_button.click()
        return self

    def check_checkbox(self):
        self.checkbox.check()
        return self

    def send(self):
        self.send_button.click()
        return self

    def close(self):
        self.close_button.click()
        return self
