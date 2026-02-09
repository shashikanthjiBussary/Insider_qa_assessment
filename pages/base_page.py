# pages/base_page.py
import os, time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def accept_cookies_if_present(self):
        # Insider sometimes uses OneTrust, sometimes CookieYes
        candidates = [
            (By.ID, "onetrust-accept-btn-handler"),
            (By.ID, "wt-cli-accept-all-btn"),
        ]
        for loc in candidates:
            try:
                WebDriverWait(self.driver, 4).until(EC.element_to_be_clickable(loc)).click()
                return
            except Exception:
                pass

    def screenshot(self, name="fail"):
        os.makedirs("screenshots", exist_ok=True)
        path = f"screenshots/{name}_{int(time.time())}.png"
        self.driver.save_screenshot(path)
        return path
