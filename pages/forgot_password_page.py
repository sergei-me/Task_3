from pages.base_page import BasePage
from locators.forgot_password_page_locators import ForgotPasswordLocators
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException


class ForgotPasswordPage(BasePage):

    def is_page_opened(self):
        return self.find_visible(ForgotPasswordLocators.TITLE)

    def enter_email(self, email):
        self.type(ForgotPasswordLocators.EMAIL_INPUT, email)

    def click_recover_button(self):
        self.click(ForgotPasswordLocators.RECOVER_BUTTON)

    def click_forgot_password_button(self):
        self.click(ForgotPasswordLocators.FORGOT_PASSWORD_LINK)

    def is_confirm_form_visible(self):
        try:
            self.find_visible(ForgotPasswordLocators.NEW_PASSWORD_INPUT)
            return True
        except NoSuchElementException:
            return False

    def click_eye_icon(self):
        self.click(ForgotPasswordLocators.PASSWORD_EYE_ICON)

    def is_password_field_active(self):
        el = self.wait.until(EC.visibility_of_element_located(ForgotPasswordLocators.NEW_PASSWORD_INPUT))
        return el.is_displayed()
