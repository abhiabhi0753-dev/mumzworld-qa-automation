from config.settings import Settings
from screens.home_screen import HomeScreen
from core.assertions import normalize_text


def test_app_search_product(mobile_driver):
    home = HomeScreen(mobile_driver)
    home.search_product(Settings.SEARCH_TERM)

    results_text = normalize_text(home.get_first_result_text())
    expected = normalize_text(Settings.SEARCH_TERM)
    assert expected in results_text, (
        f"Expected search results to contain '{Settings.SEARCH_TERM}', "
        f"but got '{results_text}'."
    )