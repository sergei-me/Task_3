from selenium.webdriver.common.by import By

class PersonalAccountLocators:
    PROFILE_BUTTON = (By.XPATH, "//a[text()='Профиль']")
    ORDER_HISTORY_BUTTON = (By.XPATH, "//a[text()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
    ORDER_HISTORY_ITEMS = (By.CSS_SELECTOR, "p.text_type_digits-default")