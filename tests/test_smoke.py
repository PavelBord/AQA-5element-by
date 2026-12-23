import re

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


@pytest.mark.smoke
def test_homepage_title(home_page: HomePage) -> None:
    home_page.open()
    expect(home_page.page).to_have_title(re.compile("5 элемент"))


@pytest.mark.smoke
def test_catalog_button_visible(home_page: HomePage) -> None:
    home_page.open()
    expect(home_page.catalog_button).to_be_visible()


@pytest.mark.smoke
def test_header_elements_visible(home_page: HomePage) -> None:
    home_page.open()
    expect(home_page.login_button).to_be_visible()
    expect(home_page.cart_button).to_be_visible()
    expect(home_page.favorites_button).to_be_visible()
    expect(home_page.compare_button).to_be_visible()
    expect(home_page.search_field).to_be_visible()


@pytest.mark.smoke
def test_search_field_accepts_query(home_page: HomePage) -> None:
    home_page.open()
    home_page.search("Honor")
    expect(home_page.search_field).to_have_value("Honor")


@pytest.mark.smoke
def test_cookie_banner_can_be_accepted(home_page: HomePage) -> None:
    home_page.open()
    home_page.wait_for_cookie_banner()
    expect(home_page.cookie_banner).to_be_visible()
    home_page.accept_cookies()
    expect(home_page.cookie_banner).to_have_count(0)


@pytest.mark.smoke
def test_cookie_banner_can_be_declined(home_page: HomePage) -> None:
    home_page.open()
    home_page.wait_for_cookie_banner()
    expect(home_page.cookie_banner).to_be_visible()
    home_page.decline_cookies()
    expect(home_page.cookie_banner).to_have_count(0)
