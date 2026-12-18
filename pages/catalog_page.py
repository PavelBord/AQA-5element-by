import json

from config import config
from pages.base_page import BasePage


class CatalogPage(BasePage):
    PATH = "/catalog/377-smartfony"

    HEADING_SELECTOR = "h1"
    PRODUCT_CARD_SELECTOR = ".c-list__item"
    PRODUCT_NAME_SELECTOR = ".c-list__title"
    PRODUCT_PRICE_SELECTOR = ".p-price.vis-desk"
    ADD_TO_CART_SELECTOR = '[data-id="add-product-to-cart"]'

    def open(self) -> None:
        super().open(self.PATH)

    def wait_for_page_load(self) -> None:
        self.heading.wait_for(state="visible", timeout=config.timeout)
        self.wait_for_products()

    def wait_for_products(self) -> None:
        self.products.first.wait_for(state="visible", timeout=config.timeout)
        # Кнопка «В корзину» становится активной только после гидратации Vue
        # (до этого у неё класс skeleton и нет обработчика клика).
        self.page.locator(
            f"{self.ADD_TO_CART_SELECTOR}:not(.skeleton)"
        ).first.wait_for(state="visible", timeout=config.timeout)

    @property
    def heading(self):
        return self.page.locator(self.HEADING_SELECTOR)

    @property
    def products(self):
        return self.page.locator(self.PRODUCT_CARD_SELECTOR)

    @property
    def add_to_cart_buttons(self):
        return self.page.locator(self.ADD_TO_CART_SELECTOR)

    def product_name(self, index: int = 0) -> str:
        return self.products.nth(index).locator(self.PRODUCT_NAME_SELECTOR).inner_text()

    def product_price(self, index: int = 0) -> str:
        return self.products.nth(index).locator(self.PRODUCT_PRICE_SELECTOR).first.inner_text()

    def product_data(self, index: int = 0) -> dict:
        raw = self.products.nth(index).get_attribute("data-product")
        return json.loads(raw) if raw else {}

    def add_first_product_to_cart(self) -> None:
        self.add_to_cart_buttons.first.click()
        self.wait_for_cart_counter()
