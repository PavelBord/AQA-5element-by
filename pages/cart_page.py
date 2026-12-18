from playwright.sync_api import Locator

from config import config
from pages.base_page import BasePage


class CartPage(BasePage):
    PATH = "/checkout"

    HEADING_SELECTOR = ".checkout-title"
    EMPTY_SELECTOR = ".checkout-empty"
    COUNT_SELECTOR = ".checkout-count"
    PRODUCT_SELECTOR = ".checkout-product"
    PRODUCT_NAME_SELECTOR = ".checkout-product__name"
    PRODUCT_PRICE_SELECTOR = ".checkout-product__price"
    TOTAL_SELECTOR = ".payment-info__total"
    ORDER_BUTTON_SELECTOR = ".payment-confirm"
    QUANTITY_INPUT_SELECTOR = ".quantity-input"
    QUANTITY_PLUS_SELECTOR = ".checkout-product__quantity > svg:last-child"
    REMOVE_ALL_SELECTOR = ".remove-all"

    def wait_for_page_load(self) -> None:
        self.page.locator(
            f"{self.HEADING_SELECTOR}, {self.EMPTY_SELECTOR}"
        ).first.wait_for(state="visible", timeout=config.timeout)

    @property
    def heading(self) -> Locator:
        return self.page.locator(self.HEADING_SELECTOR)

    @property
    def empty_state(self) -> Locator:
        return self.page.locator(self.EMPTY_SELECTOR)

    @property
    def count(self) -> Locator:
        return self.page.locator(self.COUNT_SELECTOR)

    @property
    def products(self) -> Locator:
        return self.page.locator(self.PRODUCT_SELECTOR)

    @property
    def total(self) -> Locator:
        return self.page.locator(self.TOTAL_SELECTOR)

    @property
    def order_button(self) -> Locator:
        return self.page.locator(self.ORDER_BUTTON_SELECTOR)

    @property
    def quantity_input(self) -> Locator:
        return self.page.locator(self.QUANTITY_INPUT_SELECTOR).first

    @property
    def quantity_plus_button(self) -> Locator:
        return self.page.locator(self.QUANTITY_PLUS_SELECTOR).first

    @property
    def remove_all_button(self) -> Locator:
        return self.page.locator(self.REMOVE_ALL_SELECTOR)

    def product_name(self, index: int = 0) -> str:
        return self.products.nth(index).locator(
            self.PRODUCT_NAME_SELECTOR).inner_text()

    def product_price(self, index: int = 0) -> str:
        return self.products.nth(index).locator(
            self.PRODUCT_PRICE_SELECTOR).first.inner_text()

    def increase_first_product_quantity(self) -> None:
        self.quantity_plus_button.click()

    def remove_all_products(self) -> None:
        self.remove_all_button.click()
