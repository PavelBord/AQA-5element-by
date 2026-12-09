import pytest


@pytest.mark.smoke
def test_homepage_title(home_page):
    home_page.open()
    assert "5 элемент" in home_page.title()


@pytest.mark.smoke
def test_catalog_button_visible(home_page):
    home_page.open()
    assert home_page.catalog_button.is_visible()


@pytest.mark.smoke
def test_header_elements_visible(home_page):
    home_page.open()
    assert home_page.login_button.is_visible()
    assert home_page.cart_button.is_visible()
    assert home_page.favorites_button.is_visible()
    assert home_page.compare_button.is_visible()
    assert home_page.search_field.is_visible()


@pytest.mark.smoke
def test_cookie_banner_can_be_accepted(home_page):
    home_page.open()
    home_page.wait_for_cookie_banner()
    assert home_page.cookie_banner.is_visible()
    home_page.accept_cookies()
    assert home_page.cookie_banner.count() == 0
