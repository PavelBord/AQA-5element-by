import pytest


@pytest.mark.cart
def test_add_product_to_cart(catalog_page):
    catalog_page.open()
    expected_name = catalog_page.product_name()

    catalog_page.add_first_product_to_cart()

    assert catalog_page.cart_counter.inner_text() == "1"

    cart = catalog_page.open_cart()
    assert cart.count.inner_text() == "1"
    assert cart.product_name() == expected_name
    assert "1" in cart.heading.inner_text()
    assert cart.order_button.is_visible()


@pytest.mark.cart
def test_empty_cart(cart_page):
    cart_page.open()
    assert cart_page.empty_state.is_visible()
