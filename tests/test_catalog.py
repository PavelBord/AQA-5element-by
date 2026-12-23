import re

import pytest
from playwright.sync_api import expect

from pages.catalog_page import CatalogPage
from pages.home_page import HomePage


@pytest.mark.catalog
def test_catalog_menu_opens(home_page: HomePage) -> None:
    home_page.open()
    expect(home_page.smartphones_category).to_be_hidden()
    home_page.open_catalog()
    expect(home_page.smartphones_category).to_be_visible()


@pytest.mark.catalog
def test_home_to_catalog_transition(home_page: HomePage) -> None:
    home_page.open()
    catalog = home_page.open_top_category("Смартфоны")
    expect(catalog.page).to_have_url(re.compile(r"/catalog/"))
    expect(catalog.products.first).to_be_visible()


@pytest.mark.catalog
def test_open_category_from_menu(home_page: HomePage) -> None:
    home_page.open()
    category = home_page.open_category("Смартфоны")
    expect(category.page).to_have_url(re.compile(r"/catalog/9-"))
    expect(category.heading).to_have_text("Смартфоны и гаджеты")
    subcategory = category.subcategories.filter(
        has_text=re.compile(r"^\s*Смартфоны, телефоны\s*$"))
    expect(subcategory).to_be_visible()

    phones = category.open_subcategory("Смартфоны, телефоны")
    expect(phones.page).to_have_url(re.compile(r"/catalog/65-"))
    expect(phones.heading).to_have_text("Смартфоны, телефоны")

    catalog = phones.open_subcategory("Смартфоны", expect_products=True)
    expect(catalog.page).to_have_url(re.compile(r"/catalog/377-"))
    expect(catalog.products.first).to_be_visible()


@pytest.mark.catalog
def test_catalog_page_products(catalog_page: CatalogPage) -> None:
    catalog_page.open()
    expect(catalog_page.heading).to_be_visible()
    expect(catalog_page.products.first).to_be_visible()
    expect(catalog_page.add_to_cart_buttons.first).to_be_visible()
    for index in range(3):
        card = catalog_page.products.nth(index)
        expect(card.locator(CatalogPage.PRODUCT_NAME_SELECTOR)).to_be_visible()
        expect(
            card.locator(CatalogPage.PRODUCT_PRICE_SELECTOR).first
        ).to_be_visible()


@pytest.mark.catalog
def test_product_data_matches_cards(catalog_page: CatalogPage) -> None:
    catalog_page.open()
    for index in range(3):
        data = catalog_page.product_data(index)
        card = catalog_page.products.nth(index)
        expect(
            card.locator(CatalogPage.PRODUCT_NAME_SELECTOR)
        ).to_have_text(data["name"].strip())
        assert data["price"] > 0
