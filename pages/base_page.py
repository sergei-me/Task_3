from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from config import BASE_URL
from locators.base_page_locators import BasePageLocators
from selenium.common.exceptions import ElementClickInterceptedException


class BasePage:
    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.base_url = BASE_URL
        self.wait = WebDriverWait(driver, timeout)


    def open(self, url=""):
        full_url = self.base_url + url
        self.driver.get(full_url)

        self.driver.delete_all_cookies()
        self.driver.execute_script("window.localStorage.clear();")
        self.driver.execute_script("window.sessionStorage.clear();")

        self.wait_overlay_disappear()


    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_all_elements_located(locator))


    def click(self, locator):
        self.find_visible(locator).click()

    def click_with_overlay_check(self, locator):
        try:
            self.click(locator)
        except ElementClickInterceptedException:
            self.wait_overlay_disappear()
            element = self.find_visible(locator)
            self.driver.execute_script("arguments[0].click();", element)

    def type(self, locator, text):
        el = self.find_visible(locator)
        el.clear()
        el.send_keys(text)

    def get_text(self, locator):
        return self.find_visible(locator).text

    def scroll_to(self, locator):
        element = self.find(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)


    def is_visible(self, locator, timeout=2):
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def is_present(self, locator, timeout=2):
        try:
            WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    
    def wait_overlay_disappear(self):
        try:
            self.wait.until(EC.invisibility_of_element_located(BasePageLocators.MODAL_OVERLAY))
        except TimeoutException:
            pass
    
    def wait_until_url_contains(self, substring):
        WebDriverWait(self.driver, 10).until(lambda d: substring in d.current_url)
