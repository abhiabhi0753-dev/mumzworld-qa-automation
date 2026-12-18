from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AccountScreen:
    ACCOUNT_TAB = (AppiumBy.ACCESSIBILITY_ID, "Account")
    SIGN_IN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "sign-in-btn")
    EMAIL_INPUT = (AppiumBy.ACCESSIBILITY_ID, "sign-in-email-input")
    PASSWORD_INPUT = (AppiumBy.ACCESSIBILITY_ID, "sign-in-password-input")
    SUBMIT_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "sign-in-details")
    ACCOUNT_INFO_AREA = (
        AppiumBy.XPATH,
        "//*[contains(@text, '@') or contains(@content-desc, '@')]",
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(
            driver,
            15,
            ignored_exceptions=(StaleElementReferenceException,),
        )

    def open_account_tab(self):
        self.wait.until(EC.element_to_be_clickable(self.ACCOUNT_TAB)).click()

    def tap_sign_in(self):
        self.wait.until(EC.element_to_be_clickable(self.SIGN_IN_BUTTON)).click()

    def sign_in(self, email: str, password: str):
        self.open_account_tab()
        self.tap_sign_in()

        def _enter_email(driver):
            el = driver.find_element(*self.EMAIL_INPUT)
            el.click()
            el.clear()
            el.send_keys(email)
            return True

        def _enter_password(driver):
            el = driver.find_element(*self.PASSWORD_INPUT)
            el.click()
            el.clear()
            el.send_keys(password)
            return True

        self.wait.until(_enter_email)
        self.wait.until(_enter_password)
        try:
            self.driver.hide_keyboard()
        except Exception:
            pass
        self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BUTTON)).click()

    def get_account_info_text(self) -> str:
        el = self.wait.until(EC.visibility_of_element_located(self.ACCOUNT_INFO_AREA))
        return el.text or el.get_attribute("content-desc") or ""