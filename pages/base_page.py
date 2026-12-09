from config import BASE_URL


class BasePage:

    CART_LINK_SELECTOR = '.h-drop__head:visible:has-text("Корзина")'
    CART_COUNTER_SELECTOR = '.h-drop__head:visible:has-text("Корзина") span'

    def __init__(self, page):
        self.page = page

    def open(self):
        self.page.goto(BASE_URL, wait_until="domcontentloaded")

    def title(self):
        return self.page.title()

    def url(self):
        return self.page.url

    def wait_for_load(self, state="domcontentloaded"):
        self.page.wait_for_load_state(state)

    def reload(self):
        self.page.reload()

    def screenshot(self, path):
        self.page.screenshot(path=path)

    @property
    def cart_counter(self):
        return self.page.locator(self.CART_COUNTER_SELECTOR)

    def wait_for_cart_counter(self):
        self.cart_counter.wait_for(state="visible")

    def open_cart(self):
        from pages.cart_page import CartPage

        self.page.locator(self.CART_LINK_SELECTOR).click()
        cart = CartPage(self.page)
        cart.wait_for_cart()
        return cart
