import pytest

from pages.advanced_elements_page import DragAndDropPage, DynamicWaitsPage, InfiniteScrollPage, ShadowDOMPage
from pages.beginner_elements_page import ButtonsPage, DropdownPage, InputPage, LinksPage, ModalWindowsPage, RadioPage
from pages.intermediate_elements_page import AlertsDialogsPage, DataTablePage, DatePickerPage, FormsPage, IFramesPage, MultiSelectPage, TabsWindowsPage, UploadPage


@pytest.fixture
def input_page(driver):
    input_page = InputPage(driver)
    input_page.open()
    yield input_page

@pytest.fixture
def button_page(driver):
    button_page = ButtonsPage(driver)
    button_page.open()
    yield button_page
    
@pytest.fixture
def dropdown_page(driver):
    dropdown_page = DropdownPage(driver)
    dropdown_page.open()
    yield dropdown_page

@pytest.fixture
def radio_page(driver):
    radio_page = RadioPage(driver)
    radio_page.open()
    yield radio_page

@pytest.fixture
def link_page(driver):
    link_page = LinksPage(driver)
    link_page.open()
    yield link_page
    
@pytest.fixture
def modal_page(driver):
    modal_page = ModalWindowsPage(driver)
    modal_page.open()
    yield modal_page

@pytest.fixture
def forms_page(driver):
    forms_page = FormsPage(driver)
    forms_page.open() 
    yield forms_page

@pytest.fixture
def table_page(driver):
    table_page = DataTablePage(driver)
    table_page.open()
    yield table_page

@pytest.fixture
def dialogs_page(driver):
    dialogs_page = AlertsDialogsPage(driver)
    dialogs_page.open()
    yield dialogs_page

@pytest.fixture
def date_page(driver):
    date_page = DatePickerPage(driver)
    date_page.open()
    yield date_page

@pytest.fixture
def tabs_page(driver):
    tabs_page = TabsWindowsPage(driver)
    tabs_page.open()
    yield tabs_page

@pytest.fixture
def multiselect_page(driver):
    multiselect_page = MultiSelectPage(driver)
    multiselect_page.open()
    yield multiselect_page

@pytest.fixture
def upload_page(driver):
    upload_page = UploadPage(driver)
    upload_page.open()
    yield upload_page

@pytest.fixture
def iframes_page(driver):
    iframes_page = IFramesPage(driver)
    iframes_page.open()
    yield iframes_page

@pytest.fixture
def wait_page(driver):
    wait_page = DynamicWaitsPage(driver)
    wait_page.open()
    yield wait_page

@pytest.fixture
def dragdrop_page(driver):
    dragdrop_page = DragAndDropPage(driver)
    dragdrop_page.open()
    yield dragdrop_page

@pytest.fixture
def shadow_page(driver):
    shadow_page = ShadowDOMPage(driver)
    shadow_page.open()
    yield shadow_page
    
@pytest.fixture
def scroll_page(driver):
    scroll_page = InfiniteScrollPage(driver)
    scroll_page.open()
    yield scroll_page
