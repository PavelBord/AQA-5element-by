from pages.base_page import BasePage
from pages.catalog_page import CatalogPage


class HomePage(BasePage):

    CATALOG_SELECTOR = ".h-burg__text:visible"
    SEARCH_SELECTOR = 'input[placeholder="Поиск товара"]'
    LOGIN_SELECTOR = '.h-drop__text:visible:has-text("Вход")'
    CART_SELECTOR = '.h-drop__text:visible:has-text("Корзина")'
    FAVORITES_SELECTOR = '.h-drop__text:visible:has-text("Избранное")'
    COMPARE_SELECTOR = '.h-drop__text:visible:has-text("Сравнение")'
    CATEGORY_SELECTOR = ".h-dlst__name"
    SMARTPHONES_SELECTOR = '.h-dlst__name:has-text("Смартфоны")'
    TOP_CATEGORY_SELECTOR = ".h-bot__link"
    COOKIE_BANNER_SELECTOR = ".popup-cookie"
    ACCEPT_COOKIES_SELECTOR = ".popup-cookie__confirm"
    DECLINE_COOKIES_SELECTOR = ".popup-cookie__cancel"

    @property
    def search_field(self):
        return self.page.locator(self.SEARCH_SELECTOR)

    @property
    def catalog_button(self):
        return self.page.locator(self.CATALOG_SELECTOR)

    @property
    def login_button(self):
        return self.page.locator(self.LOGIN_SELECTOR)

    @property
    def cart_button(self):
        return self.page.locator(self.CART_SELECTOR)

    @property
    def favorites_button(self):
        return self.page.locator(self.FAVORITES_SELECTOR)

    @property
    def compare_button(self):
        return self.page.locator(self.COMPARE_SELECTOR)

    @property
    def categories(self):
        return self.page.locator(self.CATEGORY_SELECTOR)

    @property
    def smartphones_category(self):
        return self.page.locator(self.SMARTPHONES_SELECTOR)

    @property
    def top_categories(self):
        return self.page.locator(self.TOP_CATEGORY_SELECTOR)

    @property
    def cookie_banner(self):
        return self.page.locator(self.COOKIE_BANNER_SELECTOR)

    @property
    def accept_cookies_button(self):
        return self.page.locator(self.ACCEPT_COOKIES_SELECTOR)

    @property
    def decline_cookies_button(self):
        return self.page.locator(self.DECLINE_COOKIES_SELECTOR)

    def open_catalog(self):
        self.catalog_button.click()

    def open_category(self, name):
        self.open_catalog()
        self.page.locator(self.CATEGORY_SELECTOR, has_text=name).click()
        catalog = CatalogPage(self.page)
        catalog.wait_for_products()
        return catalog

    def open_top_category(self, name):
        self.page.locator(self.TOP_CATEGORY_SELECTOR, has_text=name).click()
        catalog = CatalogPage(self.page)
        catalog.wait_for_products()
        return catalog

    def wait_for_cookie_banner(self):
        self.cookie_banner.wait_for(state="visible")

    def accept_cookies(self):
        self.accept_cookies_button.click()

    def decline_cookies(self):
        self.decline_cookies_button.click()

    def search(self, query):
        self.search_field.fill(query)
