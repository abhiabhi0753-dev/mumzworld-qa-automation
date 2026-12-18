import re
from playwright.sync_api import expect
from pages.base_page import BasePage


class ProductPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.loading_overlay = page.locator("div.fixed.z-\\[2000\\]")
        self.first_result_link = page.get_by_role("link", name="Pampers Ultimate Comfort").first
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

        expect(self.page).not_to_have_url(re.compile(r".*/search\?q=.*"), timeout=15000)
        return title

    def add_to_cart_and_open_cart(self):
        expect(self.loading_overlay).to_be_hidden(timeout=15000)
        expect(self.add_to_cart_button).to_be_enabled(timeout=15000)

        with self.page.expect_response(
            lambda r: "AddProductToCart" in r.url
            and r.request.method == "POST"
            and r.status == 200,
            timeout=15000,
        ) as resp_info:
            self.add_to_cart_button.click()

        resp = resp_info.value
        resp.finished()
        cart_id = resp.json()["data"]["addProductsToCart"]["cart"]["id"]

        # Sync the cartId cookie with the cart ID that received the item
        self.page.context.add_cookies(
            [
                {
                    "name": "cartId",
                    "value": cart_id,
                    "domain": "www.mumzworld.com",
                    "path": "/",
                }
            ]
        )

        # Navigate directly so the browser loads /en/cart with the updated cartId cookie
        self.page.goto("https://www.mumzworld.com/en/cart", wait_until="domcontentloaded")
        expect(self.page).to_have_url(re.compile(r".*/en/cart.*"), timeout=15000)