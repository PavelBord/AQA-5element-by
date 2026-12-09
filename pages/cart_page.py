from config import BASE_URL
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

    def open(self):
        self.page.goto(BASE_URL + self.PATH, wait_until="domcontentloaded")
        self.wait_for_cart()

    def wait_for_cart(self):
        self.page.locator(f"{self.HEADING_SELECTOR}, {self.EMPTY_SELECTOR}").first.wait_for(state="visible")

    @property
    def heading(self):
        return self.page.locator(self.HEADING_SELECTOR)

    @property
    def empty_state(self):
        return self.page.locator(self.EMPTY_SELECTOR)

    @property
    def count(self):
        return self.page.locator(self.COUNT_SELECTOR)

    @property
    def products(self):
        return self.page.locator(self.PRODUCT_SELECTOR)

    @property
    def total(self):
        return self.page.locator(self.TOTAL_SELECTOR)

    @property
    def order_button(self):
        return self.page.locator(self.ORDER_BUTTON_SELECTOR)

    def product_name(self, index=0):
        return self.products.nth(index).locator(self.PRODUCT_NAME_SELECTOR).inner_text()

    def product_price(self, index=0):
        return self.products.nth(index).locator(self.PRODUCT_PRICE_SELECTOR).inner_text()
