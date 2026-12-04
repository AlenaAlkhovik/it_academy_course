from playwright.sync_api import Page, Dialog
from pages.base_page import BasePage


class PromptBoxPage(BasePage):
    PATH = '/elements/alert/prompt'

    def __init__(self, page: Page):
        super().__init__(page)
        self.link = page.get_by_role('link', name='Click')
        self.result_text = page.locator('#result-text')
        self.dialog_type = None
        self.dialog_message = None

    def open_prompt_and_accept(self, value: str = ''):
        def handle_prompt_dialog(dialog: Dialog):
            self.dialog_type = dialog.type
            self.dialog_message = dialog.message
            dialog.accept(value)

        self.page.once('dialog', handle_prompt_dialog)
        self.link.click()
        return self
