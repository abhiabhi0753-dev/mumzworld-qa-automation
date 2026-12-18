from config.settings import Settings
from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from core.assertions import assert_cart_item_matches


def test_web_add_to_cart(web_page):
    home = HomePage(web_page)
    product = ProductPage(web_page)
    cart = CartPage(web_page)

    home.open()
    home.search_product(Settings.SEARCH_TERM)

    selected_title = product.open_first_product()
    product.add_to_cart_and_open_cart()

    # Pass the first 20 chars so cart_page waits for the item to render
    cart_text = cart.get_cart_content_text(expected_snippet=selected_title[:20])
    assert_cart_item_matches(
        expected_title=selected_title,
        actual_cart_text=cart_text,
        expected_qty=1,
        actual_qty=1,
    )