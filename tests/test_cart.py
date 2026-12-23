import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.catalog_page import CatalogPage


def _price_line(text: str) -> str:
    """Первая строка цены без лишних пробелов и NBSP."""
    first_line = text.replace("\xa0", " ").splitlines()[0]
    return " ".join(first_line.split())


def _parse_price(text: str) -> float:
    return float(_price_line(text).replace(" ", ""))


@pytest.mark.cart
def test_add_product_to_cart(catalog_page: CatalogPage) -> None:
    catalog_page.open()
    expected_name = catalog_page.product_name().strip()
    expected_price = _price_line(catalog_page.product_price())

    catalog_page.add_first_product_to_cart()

    expect(catalog_page.cart_counter).to_have_text("1")

    cart = catalog_page.open_cart()
    expect(cart.count).to_have_text("1")
    expect(
        cart.products.first.locator(CartPage.PRODUCT_NAME_SELECTOR)
    ).to_have_text(expected_name)
    expect(cart.heading).to_contain_text("1")
    expect(
        cart.products.first.locator(CartPage.PRODUCT_PRICE_SELECTOR)
    ).to_contain_text(expected_price)
    expect(cart.total).to_contain_text(expected_price)
    expect(cart.order_button).to_be_visible()


@pytest.mark.cart
def test_increase_product_quantity(catalog_page: CatalogPage) -> None:
    catalog_page.open()
    unit_price = _parse_price(catalog_page.product_price())

    catalog_page.add_first_product_to_cart()
    cart = catalog_page.open_cart()

    cart.increase_first_product_quantity()

    expect(cart.quantity_input).to_have_value("2")
    expect(cart.count).to_have_text("2")
    expect(cart.heading).to_contain_text("2")
    expected_total = f"{unit_price * 2:,.2f}".replace(",", " ")
    expect(
        cart.products.first.locator(CartPage.PRODUCT_PRICE_SELECTOR)
    ).to_contain_text(expected_total)
    expect(cart.total).to_contain_text(expected_total)


@pytest.mark.cart
def test_remove_all_products_empties_cart(catalog_page: CatalogPage) -> None:
    catalog_page.open()
    catalog_page.add_first_product_to_cart()
    cart = catalog_page.open_cart()
    expect(cart.products.first).to_be_visible()

    cart.remove_all_products()

    expect(cart.empty_state).to_be_visible()
    expect(cart.products).to_have_count(0)
    expect(cart.order_button).to_be_hidden()


@pytest.mark.cart
def test_empty_cart(cart_page: CartPage) -> None:
    cart_page.open()
    expect(cart_page.empty_state).to_be_visible()
    expect(cart_page.products).to_have_count(0)
    expect(cart_page.order_button).to_be_hidden()
