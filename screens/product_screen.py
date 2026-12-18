from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProductScreen:
    ADD_TO_CART_BUTTON = (AppiumBy.XPATH, "//android.widget.TextView[@text='Add to Cart']")
    CART_TAB = (AppiumBy.ACCESSIBILITY_ID, "Cart")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(
            driver,
            15,
            ignored_exceptions=(StaleElementReferenceException,),
        )

    def add_to_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.ADD_TO_CART_BUTTON)).click()

    def open_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.CART_TAB)).click()