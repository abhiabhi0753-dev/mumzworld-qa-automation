from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartScreen:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(
            driver,
            15,
            ignored_exceptions=(StaleElementReferenceException,),
        )

    def get_cart_item_text(self, expected_term: str) -> str:
        snippet = expected_term.lower()[:20]
        locator = (
            AppiumBy.XPATH,
            f"//*[contains(translate(@text, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{snippet}')]"
            f" | //*[contains(translate(@content-desc, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{snippet}')]"
        )
        el = self.wait.until(EC.visibility_of_element_located(locator))
        return el.text or el.get_attribute("content-desc") or ""