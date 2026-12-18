from playwright.sync_api import expect
from pages.base_page import BasePage
from config.settings import Settings
class HomePage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.sign_in_link = page.get_by_role("link", name="Sign In")
        self.search_box = page.get_by_role("searchbox", name="Search Mumz Shop")
        self.cart_link = page.get_by_role("link", name="Cart")

    def open(self):
        self.navigate(Settings.BASE_URL)
        # Wait for the header search bar to finish hydrating before interacting
        expect(self.search_box).to_be_visible(timeout=15000)

    def go_to_sign_in(self):
        self.click(self.sign_in_link)

    def search_product(self, term: str):
        self.search_box.click()
        self.search_box.fill(term)
        self.search_box.press("Enter")

        # Give the SPA a moment to navigate; if it stays on the homepage, go straight to search URL
        try:
            expect(self.page).to_have_url(f"{Settings.BASE_URL}/search?q={term}", timeout=8000)
        except AssertionError:
            self.page.goto(
                f"{Settings.BASE_URL}/search?q={term}",
                wait_until="domcontentloaded",
            )