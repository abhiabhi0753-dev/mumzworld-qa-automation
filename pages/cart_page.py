from playwright.sync_api import expect
from pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.cart_main = page.get_by_role("main")

    def get_cart_content_text(self, expected_snippet: str = "") -> str:
        expect(self.cart_main).to_be_visible(timeout=15000)

        # Wait for the cart API to hydrate instead of reading the initial "Your cart is empty!" state
        if expected_snippet:
            expect(self.cart_main).to_contain_text(expected_snippet, timeout=15000, ignore_case=True)

        return self.cart_main.inner_text()