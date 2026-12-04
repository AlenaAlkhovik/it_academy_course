from playwright.sync_api import Page
from pages.base_page import BasePage


class TextAreaPage(BasePage):
    PATH = '/elements/textarea/single'

    def __init__(self, page: Page):
        super().__init__(page)
        self.text_area = page.get_by_role('textbox', name='Text area')
        self.submit_button = page.get_by_role('button', name='Submit')
        self.result_text = page.locator('#result-text')
        self.text_area_invalid = page.locator('#id_text_area:invalid')

    def enter_text(self, text: str):
        self.text_area.fill(text)
        return self

    def clear_text(self):
        self.text_area.clear()
        return self

    def submit(self):
        self.submit_button.click()
        return self
