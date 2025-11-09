from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from locators.base_page_locators import BasePageLocators
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains

class MainPage(BasePage):

    def go_to_buns(self):
        self.click(MainPageLocators.BUN_CATEGORY)

    def go_to_sauces(self):
        self.click(MainPageLocators.SAUCE_CATEGORY)

    def go_to_fillings(self):
        self.click(MainPageLocators.FILLING_CATEGORY)

    def is_category_active(self, category_text: str) -> bool:
        locator = (
            By.XPATH,
            f"//div[contains(@class,'tab_tab_type_current')]//span[text()='{category_text}']"
        )
        try:
            self.find_visible(locator)
            return True
        except NoSuchElementException:
            return False

    def click_login_button(self):
        WebDriverWait(self.driver, 10).until(EC.invisibility_of_element_located((By.CLASS_NAME, "Modal_modal_overlay__x2ZCr")))
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(MainPageLocators.LOGIN_BUTTON))
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON))
        WebDriverWait(self.driver, 10).until(lambda driver: driver.find_element(*MainPageLocators.LOGIN_BUTTON).is_enabled())
        self.click(MainPageLocators.LOGIN_BUTTON)

    def click_profile(self):
        WebDriverWait(self.driver, 10).until(EC.invisibility_of_element_located((By.CLASS_NAME, "Modal_modal_overlay__x2ZCr")))
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(MainPageLocators.ACCAUNT_BUTTON))
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(MainPageLocators.ACCAUNT_BUTTON))
        WebDriverWait(self.driver, 10).until(lambda driver: driver.find_element(*MainPageLocators.ACCAUNT_BUTTON).is_enabled())
        self.click(MainPageLocators.ACCAUNT_BUTTON)

    def click_first_ingredient(self):
        self.click(MainPageLocators.FIRST_INGREDIENT)

    def get_ingredient_modal_title(self) -> str:
        return self.get_text(MainPageLocators.INGREDIENT_MODAL_TITLE)

    def close_modal(self):
        self.click(MainPageLocators.CLOSE_MODAL_BUTTON)
        WebDriverWait(self.driver, 10).until(EC.invisibility_of_element_located(BasePageLocators.MODAL_OVERLAY))

    def go_to_personal_account(self):
        wait = WebDriverWait(self.driver, 20)
        wait.until(EC.invisibility_of_element_located(BasePageLocators.MODAL_OVERLAY))
        account_button = wait.until(EC.element_to_be_clickable(MainPageLocators.ACCAUNT_BUTTON))
        ActionChains(self.driver).move_to_element(account_button).click().perform()
        wait.until(lambda d: "/account" in d.current_url)
    
    def go_to_login_page(self, timeout=20):
        self.open()
        wait = WebDriverWait(self.driver, timeout)
        wait.until(EC.invisibility_of_element_located(BasePageLocators.MODAL_OVERLAY))
        login_button = wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON))
        ActionChains(self.driver).move_to_element(login_button).click().perform()

    def open_ingredient_modal(self, index=1):
        ingredient = self.driver.find_element(*MainPageLocators.FIRST_INGREDIENT)
        ActionChains(self.driver).move_to_element(ingredient).click().perform()
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(MainPageLocators.INGREDIENT_MODAL))

    def close_ingredient_modal(self):
        close_btn = self.driver.find_element(*MainPageLocators.CLOSE_MODAL_BUTTON)
        ActionChains(self.driver).move_to_element(close_btn).click().perform()
        WebDriverWait(self.driver, 10).until(EC.invisibility_of_element_located(MainPageLocators.INGREDIENT_MODAL))

    def get_ingredient_counter(self):
        counter_elem = self.driver.find_element(*MainPageLocators.INGREDIENT_COUNTER)
        text = counter_elem.text
        return int(text) if text else 0

    def add_ingredient_to_order(self):
        ingredient = self.driver.find_element(*MainPageLocators.FIRST_INGREDIENT)
        ActionChains(self.driver).move_to_element(ingredient).click().perform()
    
    def click_feed(self, timeout=10):
        wait = WebDriverWait(self.driver, timeout)
        wait.until(EC.invisibility_of_element_located(BasePageLocators.MODAL_OVERLAY))
        feed_button = wait.until(EC.element_to_be_clickable(MainPageLocators.FEED_BUTTON))
        ActionChains(self.driver).move_to_element(feed_button).click().perform()

    def click_constructor(self, timeout=10):
        wait = WebDriverWait(self.driver, timeout)
        wait.until(EC.invisibility_of_element_located(BasePageLocators.MODAL_OVERLAY))
        constructor_button = wait.until(EC.element_to_be_clickable(MainPageLocators.CONSTRUCTOR_BUTTON))
        ActionChains(self.driver).move_to_element(constructor_button).click().perform()

    def wait_modal_closed(self, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(MainPageLocators.INGREDIENT_MODAL))
            return True
        except TimeoutException:
            return False
    
    def drag_bun_to_constructor(self, source, target):
        browser_name = self.driver.capabilities['browserName'].lower()
        if 'firefox' in browser_name:
            print("Drag-and-drop в Firefox не поддерживается, тест пропускаем")
            return
        actions = ActionChains(self.driver)
        actions.click_and_hold(source).move_to_element(target).release().perform()
        WebDriverWait(self.driver, 5).until(lambda d: int(self.get_text(MainPageLocators.INGREDIENT_COUNTER) or "0") > 0)

    def click_place_order(self):
        WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(MainPageLocators.PLACE_ORDER_BUTTON)).click()

    def get_order_number_from_modal(self):
        modal = WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located(MainPageLocators.ORDER_MODAL))       
        order_number_element = modal.find_element(*MainPageLocators.ORDER_NUMBER)
        def number_is_real(driver):
            text = order_number_element.text.strip()
            return text.isdigit() and len(text) >= 6

        WebDriverWait(self.driver, 15).until(number_is_real)
        order_number_text = order_number_element.text.strip()
        return order_number_text
