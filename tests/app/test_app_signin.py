from config.settings import Settings
from screens.account_screen import AccountScreen
from core.assertions import assert_user_signed_in


def test_app_sign_in(mobile_driver):
    Settings.validate_credentials()

    account = AccountScreen(mobile_driver)
    account.sign_in(Settings.EMAIL, Settings.PASSWORD)

    displayed_info = account.get_account_info_text()
    assert_user_signed_in(displayed_info, Settings.EMAIL)