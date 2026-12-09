import pytest


@pytest.mark.catalog
def test_catalog_menu_opens(home_page):
    home_page.open()

    assert not home_page.smartphones_category.is_visible()

    home_page.open_catalog()

    assert home_page.smartphones_category.is_visible()


@pytest.mark.catalog
def test_home_to_catalog_transition(home_page):
    home_page.open()
    catalog = home_page.open_top_category("Смартфоны")
    assert "/catalog/" in catalog.url()
    assert catalog.products.count() > 0


@pytest.mark.catalog
def test_catalog_page_products(catalog_page):
    catalog_page.open()
    assert catalog_page.heading.is_visible()
    assert catalog_page.products.count() > 0
    assert catalog_page.add_to_cart_buttons.count() > 0


@pytest.mark.catalog
def test_first_product_data(catalog_page):
    catalog_page.open()
    data = catalog_page.product_data()
    assert data["name"] == catalog_page.product_name()
    assert data["price"] > 0
