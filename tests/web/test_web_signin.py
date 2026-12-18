import pytest
from config.settings import Settings
from pages.home_page import HomePage
from pages.auth_page import AuthPage
from core.assertions import assert_user_signed_in


def test_web_sign_in(web_page):
    Settings.validate_credentials()

    home = HomePage(web_page)
    auth = AuthPage(web_page)

    home.open()
    home.go_to_sign_in()
    auth.fill_credentials(Settings.EMAIL, Settings.PASSWORD)

    if auth.is_captcha_blocking():
        pytest.skip(
            "Blocked by Cloudflare Turnstile (#turnstile-widget) on live production site. "
            "Requires staging environment with CAPTCHA disabled or test key enabled."
        )

    auth.submit_sign_in()
    assert_user_signed_in(auth.get_account_text(), Settings.EMAIL)