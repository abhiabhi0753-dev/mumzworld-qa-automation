```markdown
# Mumzworld QA Automation Framework (Web + Mobile)

End-to-end test automation framework for **Mumzworld** built with **Python**, **Pytest**, **Playwright** (web), and **Appium** (Android). Designed using the **Page Object Model (POM)** with shared assertions, environment-based credential management, and **zero `time.sleep()` calls**.

---

## Key Features

- **Unified Framework:** Covers both Web (`www.mumzworld.com/en`) and Android (`com.mumzworld.android`) under one Pytest configuration.
- **Page Object Model (POM):** Clean separation between UI locators/actions (`pages/` for web, `screens/` for mobile) and test logic (`tests/`).
- **Zero Hardcoded Waits:** Uses Playwright auto-waiting and Appium `WebDriverWait` with `StaleElementReferenceException` retry handling—no `time.sleep()`.
- **Stable Locators:** Prioritizes `ACCESSIBILITY_ID` (`content-desc`), `resource-id`, and verified text selectors from live `uiautomator` dumps on React Native Android screens.
- **Shared Assertions:** Reusable verification helpers in `core/assertions.py` enforce consistent validation across web and mobile flows.
- **Secure Credential Handling:** All test credentials and device parameters are loaded from `.env` via `config/settings.py` (never committed to Git).

---

## Project Structure

```text
mumzworld-qa-automation/
├── config/
│   └── settings.py          # Loads environment variables & validates credentials
├── core/
│   └── assertions.py        # Shared assertion helpers (sign-in, cart verification)
├── pages/                   # Web Page Object Model (Playwright)
├── screens/                 # Mobile Screen Object Model (Appium)
│   ├── account_screen.py    # Account tab & Sign In flow
│   ├── cart_screen.py       # Cart verification
│   ├── home_screen.py       # Search & product listing interactions
│   └── product_screen.py    # Add to cart & cart navigation
├── tests/
│   ├── conftest.py          # Shared Pytest fixtures (Playwright & Appium drivers)
│   ├── web/                 # Playwright web tests
│   └── app/                 # Appium Android tests
│       ├── test_app_smoke.py
│       ├── test_app_search.py
│       ├── test_app_signin.py
│       └── test_app_cart.py
├── pytest.ini
├── requirements.txt
└── .gitignore

```

---

## Prerequisites

* **Python 3.10+** (verified on Python 3.13)
* **Node.js & Appium 2.x** with the `uiautomator2` driver (for mobile tests)
* **Android SDK (`adb`)** with **USB Debugging** enabled on a physical device or emulator
* **Playwright browsers** (`playwright install`)

---

## Setup & Configuration

### 1. Clone & Install Dependencies

```bash
git clone [https://github.com/abhiabhi0753-dev/mumzworld-qa-automation.git](https://github.com/abhiabhi0753-dev/mumzworld-qa-automation.git)
cd mumzworld-qa-automation

python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate   # macOS / Linux

pip install -r requirements.txt
playwright install

```

### 2. Configure Environment Variables

Create a `.env` file in the project root (ignored by Git):

```env
MUMZWORLD_BASE_URL=[https://www.mumzworld.com/en](https://www.mumzworld.com/en)
MUMZWORLD_EMAIL=your_test_email@example.com
MUMZWORLD_PASSWORD=your_test_password
MUMZWORLD_SEARCH_TERM=diaper

APPIUM_SERVER_URL=[http://127.0.0.1:4723](http://127.0.0.1:4723)
ANDROID_UDID=your_device_udid_from_adb_devices
APP_PACKAGE=com.mumzworld.android
APP_ACTIVITY=com.mumzworld.android.MainActivity

```

---

## Running the Tests

### Web Suite (Playwright)

```bash
pytest tests/web/ --tb=short -v

```

### Mobile Suite (Appium Android)

1. Confirm your Android device is connected and authorized:
```bash
adb devices

```


Ensure the device shows `device` (not `unauthorized`).
2. Start the Appium server in a separate terminal:
```bash
appium

```


3. Run the mobile tests:
```bash
pytest tests/app/ --tb=short -v

```



### Run Everything with an HTML Report

```bash
pytest --html=report.html --self-contained-html -v

```

---

## Test Coverage

### Web Suite (Playwright — `tests/web/`)

| Test File | Test Case | Status | Description |
| --- | --- | --- | --- |
| `test_web_cart.py` | `test_web_add_to_cart` | PASSED | Searches for `diaper`, opens a product, adds to cart, stops at cart, and validates the item and quantity. |
| `test_web_signin.py` | `test_web_sign_in` | SKIPPED | Skipped due to Cloudflare Turnstile CAPTCHA on the live web login page (see Known Limitations below). |

### Mobile Suite (Android — `tests/app/`)

| Test File | Test Case | Status | Description |
| --- | --- | --- | --- |
| `test_app_smoke.py` | `test_app_launches` | PASSED | Verifies `com.mumzworld.android` launches cleanly on device. |
| `test_app_search.py` | `test_app_search_product` | PASSED | Searches for a product term (`diaper`) and verifies results load. |
| `test_app_signin.py` | `test_app_sign_in` | PASSED | Signs in via `.env` credentials and verifies the account email using `assert_user_signed_in`. |
| `test_app_cart.py` | `test_app_add_to_cart` | PASSED | Searches for a product, opens the product card inside `product-card-ecom`, taps **Add to Cart** (`pdp-screen-add-to-cart-container`), stops at cart, and validates the item via `assert_cart_item_matches`. |

> **Latest local verification:** Web `1 passed, 1 skipped` | Mobile `4 passed` on physical Android device.

---

## Known Limitations

* **Web Sign-In (Cloudflare Turnstile):** The live Mumzworld web login page enforces **Cloudflare Turnstile** CAPTCHA, which blocks automated headless logins. The test is gracefully skipped rather than left flaky. With more time or access to a staging environment, this would be solved via a test-environment CAPTCHA bypass, an auth API token, or a pre-authenticated Playwright `storage_state` fixture.

---

## Engineering Decisions

* **Tooling Choice (Playwright + Appium):** Playwright was chosen for web due to its built-in auto-waiting, speed, and clean API over modern web pages. Appium (`UiAutomator2`) was chosen for Android because Playwright does not automate native mobile apps.
* **Cart Assertions:** Rather than only checking that the cart page loads, assertions verify the added **product title matches** the selected item so false positives are avoided.
* **Handling React Native Animations:** Android screen transitions can throw `StaleElementReferenceException` when querying inputs right after navigation. `WebDriverWait(..., ignored_exceptions=(StaleElementReferenceException,))` paired with atomic find-and-interact callbacks keeps tests stable without `time.sleep()`.
* **Clean App State:** The `mobile_driver` fixture resets app state between tests using `terminate_app` and `activate_app` so each test runs independently.
* **Fail-Fast Configuration:** `Settings.validate_credentials()` raises a clear `ValueError` immediately if `.env` variables are missing, preventing ambiguous login failures.
* **No Checkout Execution:** Add-to-cart flows intentionally stop at the cart screen to avoid placing real orders in production environments.

```

```
