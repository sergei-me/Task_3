from pages.base_page import BasePage
from locators.order_feed_page_locators import OrderFeedPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException



class OrderFeedPage(BasePage):

    def get_total_orders_all_time(self) -> int:
        return int(self.get_text(OrderFeedPageLocators.TOTAL_ORDERS_ALL_TIME).strip())

    def get_total_orders_today(self) -> int:
        return int(self.get_text(OrderFeedPageLocators.TOTAL_ORDERS_TODAY).strip())


    def click_first_order(self):
        self.click(OrderFeedPageLocators.ORDER_LINK)

    def is_order_modal_visible(self):
        return self.is_visible(OrderFeedPageLocators.ORDER_MODAL_TITLE)


    def get_all_orders(self):
        elements = self.find_all(OrderFeedPageLocators.ORDER_ITEMS)
        return [el.text.lstrip('#') for el in elements]

    def get_all_orders_numbers(self):
        return self.get_all_orders()

    def get_in_progress_orders_numbers(self):
        elements = self.find_all(OrderFeedPageLocators.ORDERS_IN_PROGRESS, timeout=5)
        numbers = []
        for el in elements:
            text = el.text.strip()
            if text.isdigit() and len(text) >= 6:
                numbers.append(text)

        return numbers
    
    def wait_for_counters_to_update(self, initial_total, initial_today):
        WebDriverWait(self.driver, 20).until(
            lambda d: (
                self.get_total_orders_all_time() > initial_total and
                self.get_total_orders_today() > initial_today
            )
        )

    def wait_for_order_in_progress(self, order_number: str):
        try:
            WebDriverWait(self.driver, 20).until(lambda d: order_number in self.get_in_progress_orders_numbers())
            return True
        except TimeoutException:
            return False

    def close_order_modal(self):
        try:
            self.click_with_overlay_check(OrderFeedPageLocators.CLOSE_MODAL_BUTTON)
            WebDriverWait(self.driver, 10).until(EC.invisibility_of_element_located(OrderFeedPageLocators.ORDER_MODAL))
            return True
        except TimeoutException:
            return False
