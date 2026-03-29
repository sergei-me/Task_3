from selenium.webdriver.common.by import By

class OrderFeedPageLocators:
    ORDER_CARD = (By.CSS_SELECTOR, "li[class*='OrderHistory_listItem__']")
    ORDER_LINK = (By.CSS_SELECTOR, "li[class*='OrderHistory_listItem__'] a")

    ORDER_MODAL = (By.CSS_SELECTOR, "div[class*='Modal_modal']")
    ORDER_MODAL_TITLE = (By.CSS_SELECTOR, "div[class*='Modal_orderBox'] h2")
    CLOSE_MODAL_BUTTON = (By.XPATH, "//div[contains(@class,'Modal_modal')]//button[contains(@class,'close')]")

    TOTAL_ORDERS_ALL_TIME = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TOTAL_ORDERS_TODAY = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    
    ORDER_ITEMS = (By.CSS_SELECTOR, "p.text_type_digits-default")
    ORDERS_IN_PROGRESS = (By.CSS_SELECTOR, "li.text.text_type_digits-default.mb-2")
