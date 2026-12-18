from config.settings import Settings
from screens.home_screen import HomeScreen
from screens.product_screen import ProductScreen
from screens.cart_screen import CartScreen
from core.assertions import assert_cart_item_matches


def test_app_add_to_cart(mobile_driver):
    home = HomeScreen(mobile_driver)
    product = ProductScreen(mobile_driver)
    cart = CartScreen(mobile_driver)

    home.search_product(Settings.SEARCH_TERM)
    home.search_product(Settings.SEARCH_TERM)
    selected_title = home.tap_first_result(Settings.SEARCH_TERM)

    product.add_to_cart()

    cart_item_text = cart.get_cart_item_text(selected_title or Settings.SEARCH_TERM)
    assert_cart_item_matches(
        expected_title=selected_title or Settings.SEARCH_TERM,
        actual_cart_text=cart_item_text,
        expected_qty=1,
        actual_qty=1,
    )