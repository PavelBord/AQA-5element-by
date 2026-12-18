import json
import re
from typing import Any

from playwright.sync_api import Locator

from config import config
from pages.base_page import BasePage


class CatalogPage(BasePage):
    PATH = "/catalog/377-smartfony"

    HEADING_SELECTOR = "h1"
    PRODUCT_CARD_SELECTOR = ".c-list__item"
    PRODUCT_NAME_SELECTOR = ".c-list__title"
    PRODUCT_PRICE_SELECTOR = ".p-price.vis-desk"
    ADD_TO_CART_SELECTOR = '[data-id="add-product-to-cart"]'
    SUBCATEGORY_SELECTOR = ".c-index__item"

    def wait_for_heading(self) -> None:
        self.heading.wait_for(state="visible", timeout=config.timeout)

    def wait_for_page_load(self) -> None:
        self.wait_for_heading()
        self.wait_for_products()

    def wait_for_products(self) -> None:
        self.products.first.wait_for(state="visible", timeout=config.timeout)
        # Кнопка «В корзину» становится активной только после гидратации Vue
        # (до этого у неё класс skeleton и нет обработчика клика).
        self.page.locator(
            f"{self.ADD_TO_CART_SELECTOR}:not(.skeleton)"
        ).first.wait_for(state="visible", timeout=config.timeout)

    @property
    def heading(self) -> Locator:
        return self.page.locator(self.HEADING_SELECTOR)

    @property
    def products(self) -> Locator:
        return self.page.locator(self.PRODUCT_CARD_SELECTOR)

    @property
    def add_to_cart_buttons(self) -> Locator:
        return self.page.locator(self.ADD_TO_CART_SELECTOR)

    @property
    def subcategories(self) -> Locator:
        return self.page.locator(self.SUBCATEGORY_SELECTOR)

    def product_name(self, index: int = 0) -> str:
        return self.products.nth(index).locator(
            self.PRODUCT_NAME_SELECTOR).inner_text()

    def product_price(self, index: int = 0) -> str:
        return self.products.nth(index).locator(
            self.PRODUCT_PRICE_SELECTOR).first.inner_text()

    def product_data(self, index: int = 0) -> dict[str, Any]:
        raw = self.products.nth(index).get_attribute("data-product")
        if not raw:
            raise ValueError(
                f"Product card #{index} has no data-product attribute")
        data: dict[str, Any] = json.loads(raw)
        return data

    def open_subcategory(
        self,
        name: str,
        *,
        expect_products: bool = False,
    ) -> "CatalogPage":
        pattern = re.compile(rf"^\s*{re.escape(name)}\s*$")
        link = self.subcategories.filter(has_text=pattern)
        href = link.get_attribute("href")
        link.click()
        if href:
            self.page.wait_for_url(
                re.compile(re.escape(href)), timeout=config.timeout)
        self.wait_for_heading()
        if expect_products:
            self.wait_for_products()
        return self

    def add_first_product_to_cart(self) -> None:
        self.add_to_cart_buttons.first.click()
        self.wait_for_cart_counter()
