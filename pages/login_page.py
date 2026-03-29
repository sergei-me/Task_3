from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage(BasePage):

    def set_email(self, email):
        self.type(LoginPageLocators.EMAIL_INPUT, email)

    def set_password(self, password):
        self.type(LoginPageLocators.PASSWORD_INPUT, password)

    def click_login(self):
        self.click(LoginPageLocators.ENTER_ACCOUNT_BUTTON)

    def click_register(self):
        self.click(LoginPageLocators.REGISTER_LINK)

    def click_forgot_password(self):
        self.click(LoginPageLocators.FORGOT_PASSWORD_LINK)
        from pages.forgot_password_page import ForgotPasswordPage
        return ForgotPasswordPage(self.driver)

    def get_error(self):
        return self.get_text(LoginPageLocators.ERROR_MESSAGE)

    def is_error_visible(self):
        return self.is_visible(LoginPageLocators.ERROR_MESSAGE)

    def login(self, email, password):
        self.set_email(email)
        self.set_password(password)
        self.click_login()
    
    def wait_until_page_opened(self):
        WebDriverWait(self.driver, 10).until(lambda d: "/login" in d.current_url)
    
    def is_login_page_open(self):
        return "/login" in self.driver.current_url
