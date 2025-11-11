from selenium.webdriver.common.by import By

class MainPageLocators:
    LOGO = (By.XPATH, "//div[contains(@class,'header__logo')]//a")
    CONSTRUCTOR_BUTTON = (By.XPATH, "//a[@href='/' and .//p[text()='Конструктор']]")
    FEED_BUTTON = (By.XPATH, "//a[@href='/feed']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")
    ACCOUNT_BUTTON = (By.XPATH, "//a[@href='/account']")

    BUN_CATEGORY = (By.XPATH, "//span[text()='Булки']")
    SAUCE_CATEGORY = (By.XPATH, "//span[text()='Соусы']")
    FILLING_CATEGORY = (By.XPATH, "//span[text()='Начинки']")

    FIRST_INGREDIENT = (By.XPATH, "(//a[contains(@class,'BurgerIngredient_ingredient')])[1]")
    INGREDIENT_COUNTER = (By.XPATH, "(//div[contains(@class, 'counter')])[1]")
    INGREDIENT_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal')]")
    INGREDIENT_MODAL_TITLE = (By.XPATH, "//section[contains(@class, 'Modal_modal')]//h2")
    CLOSE_INGREDIENT_MODAL_BUTTON = (
        By.XPATH,
        "//section[contains(@class,'Modal_modal')]//h2[text()='Детали ингредиента']/following::button[contains(@class,'Modal_modal__close')]"
    )

    CONSTRUCTOR_TOP_BUN = (By.CLASS_NAME, "constructor-element_pos_top")
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_MODAL = (By.XPATH, "//section[contains(@class,'Modal_modal_opened')]")
    ORDER_NUMBER = (By.XPATH, "//h2[contains(@class,'Modal_modal__title')]")
