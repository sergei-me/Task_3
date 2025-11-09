from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators


class LoginPage(BasePage):

    def set_email(self, email):
        self.type(LoginPageLocators.EMAIL_INPUT, email)

    def set_password(self, password):
        self.type(LoginPageLocators.PASSWORD_INPUT, password)

    def click_login(self):
        self.click(LoginPageLocators.LOGIN_BUTTON)

    def click_register(self):
        self.click(LoginPageLocators.REGISTER_LINK)

    def click_forgot_password(self):
        self.click(LoginPageLocators.FORGOT_PASSWORD_LINK)

    def get_error(self):
        return self.get_text(LoginPageLocators.ERROR_MESSAGE)

    def is_error_visible(self):
        return self.is_visible(LoginPageLocators.ERROR_MESSAGE)

    def login(self, email, password):
        self.set_email(email)
        self.set_password(password)
        self.click_login()

