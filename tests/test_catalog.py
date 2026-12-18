import re

import pytest
from playwright.sync_api import expect

from pages.catalog_page import CatalogPage


@pytest.mark.catalog
def test_catalog_menu_opens(home_page):
    home_page.open()
    expect(home_page.smartphones_category).to_be_hidden()
    home_page.open_catalog()
    expect(home_page.smartphones_category).to_be_visible()


@pytest.mark.catalog
def test_home_to_catalog_transition(home_page):
    home_page.open()
    catalog = home_page.open_top_category("Смартфоны")
    expect(catalog.page).to_have_url(re.compile(r"/catalog/"))
    expect(catalog.products.first).to_be_visible()


@pytest.mark.catalog
def test_catalog_page_products(catalog_page):
    catalog_page.open()
    expect(catalog_page.heading).to_be_visible()
    expect(catalog_page.products.first).to_be_visible()
    expect(catalog_page.add_to_cart_buttons.first).to_be_visible()


@pytest.mark.catalog
def test_first_product_data(catalog_page):
    catalog_page.open()
    data = catalog_page.product_data()
    expect(
        catalog_page.products.first.locator(CatalogPage.PRODUCT_NAME_SELECTOR)
    ).to_have_text(data["name"].strip())
    assert data["price"] > 0
