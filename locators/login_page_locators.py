from selenium.webdriver.common.by import By


class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//div[label[text()='Email']]//input")
    PASSWORD_INPUT = (By.XPATH, "//div[label[text()='Пароль']]//input")
    ENTER_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Войти']")
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")
    ERROR_MESSAGE = (By.XPATH, "//p[text()='Некорректный пароль']")