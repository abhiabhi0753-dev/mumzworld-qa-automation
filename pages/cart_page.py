from playwright.sync_api import expect
from pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.cart_main = page.get_by_role("main")

    def get_cart_content_text(self, expected_snippet: str) -> str:
        try:
            expect(self.cart_main).to_contain_text(
                expected_snippet, timeout=10000, ignore_case=True
            )
        except AssertionError:
            self.page.reload(wait_until="domcontentloaded")
            expect(self.cart_main).to_contain_text(
                expected_snippet, timeout=15000, ignore_case=True
            )
        return self.cart_main.inner_text()