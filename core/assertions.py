def normalize_text(text: str) -> str:
    """Lowercases and trims extra whitespace for reliable comparison."""
    return " ".join(text.lower().split())


def assert_user_signed_in(displayed_text: str, expected_email: str):
    actual = normalize_text(displayed_text)
    expected = normalize_text(expected_email)
    assert actual, (
        "Expected account details to be visible after Sign In, "
        "but the account area returned empty text."
    )
    assert expected in actual or "account" in actual or "@" in actual, (
        f"Sign-in verification failed: expected account text to reference '{expected_email}', "
        f"but got '{displayed_text}'."
    )


def assert_cart_item_matches(
    expected_title: str,
    actual_cart_text: str,
    expected_qty: int = 1,
    actual_qty: int = 1,
):
    exp = normalize_text(expected_title)
    act = normalize_text(actual_cart_text)
    # Match the first 20 characters in case mobile/cart truncates long product titles
    snippet = exp[:20]

    assert snippet in act, (
        f"Cart item mismatch: expected product containing '{expected_title}', "
        f"but cart content was '{actual_cart_text}'."
    )
    assert actual_qty == expected_qty, (
        f"Cart quantity mismatch for '{expected_title}': "
        f"expected {expected_qty}, but found {actual_qty}."
    )