from playwright.sync_api import Page
from pages.base_page import BasePage


class DragAndDropImagesPage(BasePage):
    PATH = '/elements/dragndrop/images'

    def __init__(self, page: Page):
        super().__init__(page)
        self.source_square = page.locator('#rect-droppable1')
        self.image = page.locator('.rect-draggable')
        self.valid_target = page.locator('#rect-droppable2')
        self.invalid_target = page.get_by_role('heading', name='Drag-n-drop', level=1)
        self.image_in_source = self.source_square.locator('.rect-draggable')
        self.image_in_target = self.valid_target.locator('.rect-draggable')

    def drag_to_valid_target(self):
        self.image.drag_to(self.valid_target)
        return self

    def drag_to_invalid_target(self):
        self.image.drag_to(self.invalid_target)
        return self
