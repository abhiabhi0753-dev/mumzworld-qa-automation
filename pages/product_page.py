from playwright.sync_api import expect
from pages.base_page import BasePage
from config.settings import Settings

from playwright.sync_api import expect
from pages.base_page import BasePage


class ProductPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.loading_overlay = page.locator("div.fixed.z-\\[2000\\]")
        self.first_result_link = page.get_by_role("link", name="Pampers Ultimate Comfort").first
        # .first prevents strict-mode violation if multiple Add to Cart buttons exist
        self.add_to_cart_button = page.get_by_role("button", name="Add to Cart").first
        self.view_cart_link = page.get_by_role("link", name="View Cart")

    def open_first_product(self) -> str:
        expect(self.first_result_link).to_be_attached(timeout=20000)
        title = (
            self.first_result_link.get_attribute("title")
            or self.first_result_link.inner_text().strip()
        )

        try:
            expect(self.loading_overlay).to_be_hidden(timeout=15000)
            self.first_result_link.click()
        except AssertionError:
            href = self.first_result_link.get_attribute("href")
            if not href:
                raise
            product_url = href if href.startswith("http") else f"https://www.mumzworld.com{href}"
            self.page.goto(product_url, wait_until="domcontentloaded")

        # Confirm we actually left the search results page and landed on the product page
        expect(self.page).not_to_have_url(r".*/search\?q=.*", timeout=15000)
        return title

    def add_to_cart_and_open_cart(self):
        self.click(self.add_to_cart_button)
        self.click(self.view_cart_link)