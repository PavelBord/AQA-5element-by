from typing import TYPE_CHECKING

from config import config

if TYPE_CHECKING:
    from pages.cart_page import CartPage


class BasePage:

    CART_LINK_SELECTOR = '.h-drop__head:has-text("Корзина")'
    CART_COUNTER_SELECTOR = '.h-drop__head:has-text("Корзина") span'

    def __init__(self, page):
        self.page = page

    def open(self, path: str = "") -> None:
        url = f"{config.base_url}{path}"
        self.page.goto(url, wait_until="domcontentloaded",
                       timeout=config.timeout)
        self.wait_for_page_load()

    def wait_for_page_load(self) -> None:
        pass

    def title(self) -> str:
        return self.page.title()

    def url(self) -> str:
        return self.page.url

    def wait_for_load(self, state: str = "domcontentloaded") -> None:
        self.page.wait_for_load_state(state)

    def reload(self) -> None:
        self.page.reload()

    def screenshot(self, path: str) -> None:
        self.page.screenshot(path=path, full_page=True)

    @property
    def cart_counter(self):
        return self.page.locator(self.CART_COUNTER_SELECTOR)

    def wait_for_cart_counter(self) -> None:
        self.cart_counter.wait_for(state="visible", timeout=config.timeout)

    def open_cart(self) -> "CartPage":
        from pages.cart_page import CartPage
        self.page.locator(self.CART_LINK_SELECTOR).click()
        cart = CartPage(self.page)
        cart.wait_for_cart()
        return cart
