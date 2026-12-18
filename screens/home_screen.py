from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomeScreen:
    SEARCH_BAR = (AppiumBy.XPATH, "//*[contains(@text, 'Search') or contains(@content-desc, 'Search')]")
    SEARCH_INPUT = (AppiumBy.XPATH, "//android.widget.EditText[@focusable='true']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(
            driver,
            15,
            ignored_exceptions=(StaleElementReferenceException,),
        )
        
    def tap_first_result(self, expected_term: str = "diaper") -> str:
        term = expected_term.lower()
        locator = (
            AppiumBy.XPATH,
            f"//android.widget.TextView[contains(translate(@text, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{term}')]"
            f" | //*[@content-desc and contains(translate(@content-desc, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{term}')]",
        )

        def _click_when_ready(driver):
            elements = driver.find_elements(*locator)
            for el in elements:
                title = (el.text or el.get_attribute("content-desc") or "").strip()
                # Skip the search bar echo itself (exact single word)
                if title and title.lower() != term:
                    el.click()
                    return title
            return False

        return self.wait.until(_click_when_ready)

    def open_search(self):
        self.wait.until(EC.element_to_be_clickable(self.SEARCH_BAR)).click()

    def search_product(self, term: str):
        self.open_search()

        def _type_when_ready(driver):
            search_box = driver.find_element(*self.SEARCH_INPUT)
            search_box.click()
            search_box.send_keys(term)
            return True

        self.wait.until(_type_when_ready)
        self.driver.execute_script("mobile: performEditorAction", {"action": "search"})

    def get_first_result_text(self, expected_term: str = "diaper") -> str:
        locator = (
            AppiumBy.XPATH,
            f"//*[contains(translate(@text, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{expected_term.lower()}')]"
            f" | //*[contains(translate(@content-desc, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{expected_term.lower()}')]"
        )
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text or element.get_attribute("content-desc") or ""