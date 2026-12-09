import pytest
from playwright.sync_api import sync_playwright

from config import HEADLESS, SLOW_MO
from pages.cart_page import CartPage
from pages.catalog_page import CatalogPage
from pages.home_page import HomePage


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        instance = p.chromium.launch(headless=HEADLESS, slow_mo=SLOW_MO)
        yield instance
        instance.close()


@pytest.fixture
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture
def home_page(page):
    return HomePage(page)


@pytest.fixture
def catalog_page(page):
    return CatalogPage(page)


@pytest.fixture
def cart_page(page):
    return CartPage(page)
