import json

from config import BASE_URL
from pages.base_page import BasePage


class CatalogPage(BasePage):

    PATH = "/catalog/377-smartfony"

    HEADING_SELECTOR = "h1"
    PRODUCT_CARD_SELECTOR = ".c-list__item"
    PRODUCT_NAME_SELECTOR = ".c-list__title"
    PRODUCT_PRICE_SELECTOR = ".p-price.vis-desk"
    ADD_TO_CART_SELECTOR = '[data-id="add-product-to-cart"]'

    def open(self):
        self.page.goto(BASE_URL + self.PATH, wait_until="domcontentloaded")
        self.wait_for_products()

    def wait_for_products(self):
        self.products.first.wait_for(state="visible")

    @property
    def heading(self):
        return self.page.locator(self.HEADING_SELECTOR)

    @property
    def products(self):
        return self.page.locator(self.PRODUCT_CARD_SELECTOR)

    @property
    def add_to_cart_buttons(self):
        return self.page.locator(self.ADD_TO_CART_SELECTOR)

    def product_name(self, index=0):
        return self.products.nth(index).locator(self.PRODUCT_NAME_SELECTOR).inner_text()

    def product_price(self, index=0):
        return self.products.nth(index).locator(self.PRODUCT_PRICE_SELECTOR).first.inner_text()

    def product_data(self, index=0):
        raw = self.products.nth(index).get_attribute("data-product")
        return json.loads(raw)

    def add_first_product_to_cart(self):
        self.add_to_cart_buttons.first.click()
        self.wait_for_cart_counter()
