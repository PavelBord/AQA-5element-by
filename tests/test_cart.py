import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage


@pytest.mark.cart
def test_add_product_to_cart(catalog_page):
    catalog_page.open()
    expected_name = catalog_page.product_name().strip()

    catalog_page.add_first_product_to_cart()

    expect(catalog_page.cart_counter).to_have_text("1")

    cart = catalog_page.open_cart()
    expect(cart.count).to_have_text("1")
    expect(
        cart.products.first.locator(CartPage.PRODUCT_NAME_SELECTOR)
    ).to_have_text(expected_name)
    expect(cart.heading).to_contain_text("1")
    expect(cart.order_button).to_be_visible()


@pytest.mark.cart
def test_empty_cart(cart_page):
    cart_page.open()
    expect(cart_page.empty_state).to_be_visible()
