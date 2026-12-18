from typing import TYPE_CHECKING

from playwright.sync_api import Locator, Page

from config import config

if TYPE_CHECKING:
    from pages.cart_page import CartPage


class BasePage:
    PATH = ""

    CART_LINK_SELECTOR = '.h-drop__head:has-text("Корзина")'
    CART_COUNTER_SELECTOR = '.h-drop__head:has-text("Корзина") span'

    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self) -> None:
        url = f"{config.base_url}{self.PATH}"
        self.page.goto(url, wait_until="domcontentloaded",
                       timeout=config.timeout)
        self.wait_for_page_load()

    def wait_for_page_load(self) -> None:
        pass

    def title(self) -> str:
        return self.page.title()

    def url(self) -> str:
        return self.page.url

    def screenshot(self, path: str) -> None:
        self.page.screenshot(path=path, full_page=True)

    @property
    def cart_counter(self) -> Locator:
        return self.page.locator(self.CART_COUNTER_SELECTOR).first

    def wait_for_cart_counter(self) -> None:
        self.cart_counter.wait_for(state="visible", timeout=config.timeout)

    def open_cart(self) -> "CartPage":
        from pages.cart_page import CartPage

        self.page.locator(self.CART_LINK_SELECTOR).first.click()
        cart = CartPage(self.page)
        cart.wait_for_page_load()
        return cart
