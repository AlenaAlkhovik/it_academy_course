import pytest

from pages.button_disabled_page import DisabledButtonPage
from pages.inputs_text_input_page import InputsTextInputPage
from pages.new_tab_link_page import NewTabLinkPage
from pages.single_checkbox_page import SingleCheckboxPage
from pages.single_select_page import SingleSelectPage
from pages.text_area_page import TextAreaPage
from pages.prompt_box_page import PromptBoxPage
from pages.drag_and_drop_images_page import DragAndDropImagesPage
from pages.iframe_page import IFramePage
from pages.popup_modal_page import PopupModalPage


@pytest.fixture
def disabled_button_page(page):
    return DisabledButtonPage(page)


@pytest.fixture
def inputs_text_input_page(page):
    return InputsTextInputPage(page)


@pytest.fixture
def single_checkbox_page(page):
    return SingleCheckboxPage(page)


@pytest.fixture
def single_select_page(page):
    return SingleSelectPage(page)


@pytest.fixture
def new_tab_link_page(page):
    return NewTabLinkPage(page)


@pytest.fixture
def text_area_page(page):
    return TextAreaPage(page)


@pytest.fixture
def prompt_box_page(page):
    return PromptBoxPage(page)


@pytest.fixture
def iframe_page(page):
    return IFramePage(page)


@pytest.fixture
def drag_and_drop_images_page(page):
    return DragAndDropImagesPage(page)


@pytest.fixture
def popup_modal_page(page):
    return PopupModalPage(page)
