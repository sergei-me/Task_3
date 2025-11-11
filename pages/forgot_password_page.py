from pages.base_page import BasePage
from locators.forgot_password_page_locators import ForgotPasswordLocators


class ForgotPasswordPage(BasePage):

    def is_page_opened(self):
        return self.is_visible(ForgotPasswordLocators.TITLE)


    def enter_email(self, email: str):
        self.type(ForgotPasswordLocators.EMAIL_INPUT, email)

    def click_recover_button(self):
        self.click(ForgotPasswordLocators.RECOVER_BUTTON)

    def click_forgot_password_button(self):
        self.click(ForgotPasswordLocators.FORGOT_PASSWORD_LINK)

    def click_eye_icon(self):
        self.click(ForgotPasswordLocators.PASSWORD_EYE_ICON)


    def is_confirm_form_visible(self):
        return self.is_visible(ForgotPasswordLocators.NEW_PASSWORD_INPUT)

    def is_password_field_active(self):
        return self.is_visible(ForgotPasswordLocators.NEW_PASSWORD_INPUT)

