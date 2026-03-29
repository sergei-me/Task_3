from pages.base_page import BasePage
from locators.personal_account_page_locators import PersonalAccountLocators
from pages.login_page import LoginPage
from config import ORDER_HISTORY_URL
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException


class PersonalAccountPage(BasePage):

    def go_to_profile(self):
        self.click_with_overlay_check(PersonalAccountLocators.PROFILE_BUTTON)
        return self

    def go_to_order_history(self):
        self.click_with_overlay_check(PersonalAccountLocators.ORDER_HISTORY_BUTTON)
        return self

    def logout(self):
        self.wait_until_url_contains("/account/profile")
        self.click_with_overlay_check(PersonalAccountLocators.LOGOUT_BUTTON)
        return LoginPage(self.driver)

    def is_profile_page_open(self):
        try:
            WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(PersonalAccountLocators.PROFILE_BUTTON))
            return True
        except TimeoutException:
            return False

    def is_order_history_open(self):
        return self.driver.current_url == ORDER_HISTORY_URL

    def get_user_orders(self):
        self.go_to_order_history()
        elements = self.find_all(PersonalAccountLocators.ORDER_HISTORY_ITEMS)
        return [el.text.lstrip("#") for el in elements]
