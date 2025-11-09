from pages.base_page import BasePage
from locators.order_feed_page_locators import OrderFeedPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

class OrderFeedPage(BasePage):

    def get_total_orders_all_time(self):
        text = self.get_text(OrderFeedPageLocators.TOTAL_ORDERS_ALL_TIME)
        return int(text.strip())

    def get_total_orders_today(self):
        text = self.get_text(OrderFeedPageLocators.TOTAL_ORDERS_TODAY)
        return int(text.strip())

    def click_first_order(self):
        try:
            WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(OrderFeedPageLocators.ORDER_LINK)).click()

        except TimeoutException:
            raise Exception("Не удалось кликнуть по первому заказу, элемент не найден или не кликабелен")

    def is_order_modal_visible(self):
        try:
            WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(OrderFeedPageLocators.ORDER_MODAL_TITLE))
            return True
        except TimeoutException:
            return False

    def get_orders_in_progress(self):
        return len(self.driver.find_elements(*OrderFeedPageLocators.ORDERS_IN_PROGRESS))
    
    def get_all_orders(self):
        elements = self.find_all(OrderFeedPageLocators.ORDER_ITEMS)
        return [el.text.lstrip('#') for el in elements]
    
    def get_all_orders_numbers(self):
        elements = self.wait.until(EC.visibility_of_all_elements_located(OrderFeedPageLocators.ORDER_ITEMS))
        return [el.text.lstrip('#') for el in elements]
    
    def get_in_progress_orders_numbers(self):
        try:
            elements = WebDriverWait(self.driver, 10).until(EC.presence_of_all_elements_located(OrderFeedPageLocators.ORDERS_IN_PROGRESS))
        except TimeoutException:
            return []
        numbers = []

        for i, el in enumerate(elements, start=1):
            text = el.text.strip()
            if text.isdigit() and len(text) >= 6:
                numbers.append(text)
        return numbers

    def wait_for_in_progress_order(self, order_number, attempts=5):
        for _ in range(attempts):
            if order_number in self.get_in_progress_orders_numbers():
                return True
        return False