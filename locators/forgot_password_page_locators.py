from selenium.webdriver.common.by import By


class ForgotPasswordLocators:
    TITLE = (By.XPATH, "//h2[text()='Восстановление пароля']")
    EMAIL_INPUT = (By.XPATH, "//input[@name='name']")
    RECOVER_BUTTON = (By.XPATH, "//button[text()='Восстановить']")

    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")

    NEW_PASSWORD_INPUT = (By.NAME, "Введите новый пароль")
    PASSWORD_EYE_ICON = (By.CSS_SELECTOR, "div.input__icon.input__icon-action")

