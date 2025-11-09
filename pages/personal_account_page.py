from pages.base_page import BasePage
from locators.personal_account_page_locators import PersonalAccountLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from locators.base_page_locators import BasePageLocators
from config import PROFILE_URL, ORDER_HISTORY_URL



class PersonalAccountPage(BasePage):

    def click_profile(self, timeout=20):
        wait = WebDriverWait(self.driver, timeout)
        wait.until(EC.invisibility_of_element_located(BasePageLocators.MODAL_OVERLAY))
        profile_button = wait.until(EC.element_to_be_clickable(PersonalAccountLocators.PROFILE_BUTTON))
        ActionChains(self.driver).move_to_element(profile_button).click().perform()

    def click_order_history(self, timeout=20):
        wait = WebDriverWait(self.driver, timeout)
        wait.until(EC.invisibility_of_element_located(BasePageLocators.MODAL_OVERLAY))
        order_history_button = wait.until(EC.element_to_be_clickable(PersonalAccountLocators.ORDER_HISTORY_BUTTON))
        ActionChains(self.driver).move_to_element(order_history_button).click().perform()

    def click_logout(self, timeout=20):
        wait = WebDriverWait(self.driver, timeout)
        wait.until(EC.invisibility_of_element_located(BasePageLocators.MODAL_OVERLAY))
        logout_button = wait.until(EC.element_to_be_clickable(PersonalAccountLocators.LOGOUT_BUTTON))
        ActionChains(self.driver).move_to_element(logout_button).click().perform()

    def is_profile_page_opened(self):
        try:
            WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(PersonalAccountLocators.PROFILE_BUTTON))
            return self.driver.current_url == PROFILE_URL
        except TimeoutException:
            return False
    
    def is_order_history_opened(self):
        try:
            WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(PersonalAccountLocators.ORDER_HISTORY_BUTTON))
            return self.driver.current_url == ORDER_HISTORY_URL
        except TimeoutException:
            return False

    def is_login_page_opened(self):
        try:
            WebDriverWait(self.driver, 10).until(lambda d: "/login" in d.current_url)
            return True
        except TimeoutException:
            return False
        
    def get_user_orders(self):
        self.click_order_history()
        elements = self.wait.until(EC.visibility_of_all_elements_located(PersonalAccountLocators.ORDER_HISTORY_ITEMS))
        return [el.text.lstrip('#') for el in elements]
