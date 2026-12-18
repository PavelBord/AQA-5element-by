from playwright.sync_api import Locator
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from config import config
from pages.base_page import BasePage
from pages.catalog_page import CatalogPage


class HomePage(BasePage):

    CATALOG_SELECTOR = ".h-burg__text:visible"
    CATALOG_OPENED_SELECTOR = '.h-burg__text[data-id="catalog-menu-opened"]'
    SEARCH_SELECTOR = 'input[placeholder="Поиск товара"]'
    LOGIN_SELECTOR = '.h-drop__text:has-text("Вход")'
    CART_SELECTOR = '.h-drop__text:has-text("Корзина")'
    FAVORITES_SELECTOR = '.h-drop__text:has-text("Избранное")'
    COMPARE_SELECTOR = '.h-drop__text:has-text("Сравнение")'
    CATEGORY_SELECTOR = ".h-dlst__name"
    SMARTPHONES_SELECTOR = '.h-dlst__name:has-text("Смартфоны")'
    TOP_CATEGORY_SELECTOR = ".h-bot__link"
    COOKIE_BANNER_SELECTOR = ".popup-cookie"
    ACCEPT_COOKIES_SELECTOR = ".popup-cookie__confirm"
    DECLINE_COOKIES_SELECTOR = ".popup-cookie__cancel"

    COOKIE_BANNER_TIMEOUT_MS = 5000
    MENU_OPEN_ATTEMPTS = 5
    MENU_OPEN_TIMEOUT_MS = 1500

    def wait_for_page_load(self) -> None:
        self.catalog_button.wait_for(state="visible", timeout=config.timeout)

    @property
    def search_field(self) -> Locator:
        return self.page.locator(self.SEARCH_SELECTOR)

    @property
    def catalog_button(self) -> Locator:
        return self.page.locator(self.CATALOG_SELECTOR).first

    @property
    def login_button(self) -> Locator:
        return self.page.locator(self.LOGIN_SELECTOR)

    @property
    def cart_button(self) -> Locator:
        return self.page.locator(self.CART_SELECTOR)

    @property
    def favorites_button(self) -> Locator:
        return self.page.locator(self.FAVORITES_SELECTOR)

    @property
    def compare_button(self) -> Locator:
        return self.page.locator(self.COMPARE_SELECTOR)

    @property
    def categories(self) -> Locator:
        return self.page.locator(self.CATEGORY_SELECTOR)

    @property
    def smartphones_category(self) -> Locator:
        return self.page.locator(self.SMARTPHONES_SELECTOR)

    @property
    def top_categories(self) -> Locator:
        return self.page.locator(self.TOP_CATEGORY_SELECTOR)

    @property
    def cookie_banner(self) -> Locator:
        return self.page.locator(self.COOKIE_BANNER_SELECTOR)

    @property
    def accept_cookies_button(self) -> Locator:
        return self.page.locator(self.ACCEPT_COOKIES_SELECTOR)

    @property
    def decline_cookies_button(self) -> Locator:
        return self.page.locator(self.DECLINE_COOKIES_SELECTOR)

    def open_catalog(self) -> None:
        opened = self.page.locator(self.CATALOG_OPENED_SELECTOR).first
        # До гидратации Vue клик по кнопке может потеряться — повторяем,
        # пока меню реально не откроется.
        for _ in range(self.MENU_OPEN_ATTEMPTS):
            self.catalog_button.click()
            try:
                opened.wait_for(
                    state="attached", timeout=self.MENU_OPEN_TIMEOUT_MS)
                return
            except PlaywrightTimeoutError:
                continue
        opened.wait_for(state="attached", timeout=config.timeout)

    def open_category(self, name: str) -> CatalogPage:
        self.open_catalog()
        self.page.locator(self.CATEGORY_SELECTOR, has_text=name).click()
        catalog = CatalogPage(self.page)
        catalog.wait_for_heading()
        return catalog

    def open_top_category(self, name: str) -> CatalogPage:
        self.page.locator(self.TOP_CATEGORY_SELECTOR, has_text=name).click()
        catalog = CatalogPage(self.page)
        catalog.wait_for_page_load()
        return catalog

    def wait_for_cookie_banner(self) -> None:
        self.cookie_banner.wait_for(
            state="visible", timeout=self.COOKIE_BANNER_TIMEOUT_MS)

    def accept_cookies(self) -> None:
        self.accept_cookies_button.click()

    def decline_cookies(self) -> None:
        self.decline_cookies_button.click()

    def search(self, query: str) -> None:
        self.search_field.fill(query)
