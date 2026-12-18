from playwright.sync_api import Page, Locator, expect


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str):
        self.page.goto(url, wait_until="domcontentloaded")

    def click(self, locator: Locator, timeout: int = 15000):
        # Playwright auto-waits for visibility and stability before clicking
        expect(locator).to_be_visible(timeout=timeout)
        locator.click()

    def fill(self, locator: Locator, value: str, timeout: int = 15000):
        expect(locator).to_be_visible(timeout=timeout)
        locator.fill(value)