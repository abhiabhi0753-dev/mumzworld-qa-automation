from pages.base_page import BasePage


class AuthPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.email_input = page.get_by_role("textbox", name="Email")
        self.password_input = page.get_by_role("textbox", name="Password")
        self.turnstile_widget = page.locator("#turnstile-widget")
        # Exact ID avoids colliding with "Sign in with Google"
        self.sign_in_button = page.locator("#sign_in_button")
        self.account_link = page.get_by_role("link", name="Account")

    def fill_credentials(self, email: str, password: str):
        self.fill(self.email_input, email)
        self.fill(self.password_input, password)

    def is_captcha_blocking(self) -> bool:
        """Detects Cloudflare Turnstile or a disabled submit button after filling valid creds."""
        return self.turnstile_widget.count() > 0 or self.sign_in_button.is_disabled()

    def submit_sign_in(self):
        self.click(self.sign_in_button)

    def get_account_text(self) -> str:
        return self.account_link.inner_text()