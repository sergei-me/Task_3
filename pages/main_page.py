from pages.base_page import BasePage
from locators.base_page_locators import BasePageLocators
from locators.main_page_locators import MainPageLocators
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException


class MainPage(BasePage):


    def go_to_buns(self):
        self.click_with_overlay_check(MainPageLocators.BUN_CATEGORY)

    def go_to_sauces(self):
        self.click_with_overlay_check(MainPageLocators.SAUCE_CATEGORY)

    def go_to_fillings(self):
        self.click_with_overlay_check(MainPageLocators.FILLING_CATEGORY)

    def is_category_active(self, category_text: str) -> bool:
        locator = (By.XPATH, f"//div[contains(@class,'tab_tab_type_current')]//span[text()='{category_text}']")
        return self.is_visible(locator)


    def click_login_button(self):
        button = self.find_visible(MainPageLocators.LOGIN_BUTTON)
        overlay_locator = (BasePageLocators.MODAL_OVERLAY)
        try:
            WebDriverWait(self.driver, 10).until(EC.invisibility_of_element_located(overlay_locator))
        except TimeoutException:
            pass
        self.driver.execute_script("arguments[0].click();", button)
        from pages.login_page import LoginPage
        return LoginPage(self.driver)

    def go_to_profile(self):
        self.click_with_overlay_check(MainPageLocators.ACCOUNT_BUTTON)
        from pages.personal_account_page import PersonalAccountPage
        return PersonalAccountPage(self.driver)


    def add_first_ingredient(self):
        try:
            WebDriverWait(self.driver, 10).until(EC.invisibility_of_element_located(BasePageLocators.MODAL_OVERLAY))
        except TimeoutException:
            pass
        element = self.find_visible(MainPageLocators.FIRST_INGREDIENT)
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)

    def get_ingredient_modal_title(self) -> str:
        return self.get_text(MainPageLocators.INGREDIENT_MODAL_TITLE)

    def get_ingredient_counter(self) -> int:
        text = self.get_text(MainPageLocators.INGREDIENT_COUNTER)
        return int(text) if text else 0

    def go_to_feed(self):
        self.click_with_overlay_check(MainPageLocators.FEED_BUTTON)

    def go_to_constructor(self):
        self.click_with_overlay_check(MainPageLocators.CONSTRUCTOR_BUTTON)


    def drag_bun_to_constructor(self):
        browser_name = self.driver.capabilities["browserName"].lower()
        if "firefox" in browser_name:
            print("Drag-and-drop не поддерживается Firefox — тест пропущен")
            return
        source = self.find(MainPageLocators.FIRST_INGREDIENT)
        target = self.find(MainPageLocators.CONSTRUCTOR_TOP_BUN)
        actions = ActionChains(self.driver)
        actions.drag_and_drop(source, target).perform()
        self.wait.until(lambda d: self.get_ingredient_counter() > 0)

    def click_place_order(self):
        self.click_with_overlay_check(MainPageLocators.PLACE_ORDER_BUTTON)
    
    def close_ingredient_modal(self):
        try:
            close_button = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(MainPageLocators.CLOSE_INGREDIENT_MODAL_BUTTON))
        except TimeoutException:

            return False
        try:
            close_button.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", close_button)
        try:
            WebDriverWait(self.driver, 10).until(EC.invisibility_of_element_located(BasePageLocators.MODAL_OVERLAY))
            return True
        except TimeoutException:
            return False

    def get_order_number_from_modal(self):
        WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located(MainPageLocators.ORDER_MODAL))

        def number_is_real(driver):
            try:
                element = driver.find_element(*MainPageLocators.ORDER_NUMBER)
                text = element.text.strip()
                return text.isdigit() and len(text) >= 6
            except Exception:
                return False

        WebDriverWait(self.driver, 15).until(number_is_real)
        return self.driver.find_element(*MainPageLocators.ORDER_NUMBER).text.strip()

        