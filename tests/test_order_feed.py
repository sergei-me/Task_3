import allure
import pytest
import requests
from pages.order_feed_page import OrderFeedPage
from locators.order_feed_page_locators import OrderFeedPageLocators
from locators.main_page_locators import MainPageLocators
from pages.main_page import MainPage
from pages.personal_account_page import PersonalAccountPage
from config import API_URL
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestOrderFeed:

    @allure.title("Открытие всплывающего окна с деталями заказа при клике на заказ")
    def test_order_modal_opens_on_click(self, login_user):
        driver = login_user

        main_page = MainPage(driver)
        feed_page = OrderFeedPage(driver)
        main_page.click_feed()

        with allure.step("Кликаем по первому заказу"):
            feed_page.click_first_order()

        with allure.step("Проверяем, что открылось модальное окно"):
            assert feed_page.is_order_modal_visible(), "Модальное окно не открылось"


    @allure.title("Заказы пользователя из истории отображаются в ленте заказов")
    def test_user_orders_appear_in_feed(self, login_user):
        driver = login_user

        main_page = MainPage(driver)
        personal_account_page = PersonalAccountPage(driver)
        feed_page = OrderFeedPage(driver)

        with allure.step("Переходим в личный кабинет пользователя и получаем номера заказов"):
            main_page.go_to_personal_account()
            order_numbers = personal_account_page.get_user_orders()

        with allure.step("Открываем ленту заказов и собираем номера всех заказов"):
            main_page.click_feed()
            feed_orders = feed_page.get_all_orders_numbers()

        with allure.step("Проверяем, что хотя бы один заказ пользователя есть в ленте"):
            assert any(order in feed_orders for order in order_numbers), "Заказ пользователя не найден в ленте"

    @allure.title("Счётчики 'Выполнено за всё время' и 'Выполнено за сегодня' увеличиваются после нового заказа")
    def test_orders_counters_increases(self, driver, login_user, create_user_api):
        main_page = MainPage(driver)

        with allure.step("Переходим в ленту заказов"):
            main_page.click_feed()

        with allure.step("Ждем появления счетчиков 'Выполнено за всё время' и 'Выполнено за сегодня'"):
            WebDriverWait(driver, 10).until(EC.visibility_of_element_located(OrderFeedPageLocators.TOTAL_ORDERS_ALL_TIME))
            WebDriverWait(driver, 10).until(EC.visibility_of_element_located(OrderFeedPageLocators.TOTAL_ORDERS_TODAY))

        with allure.step("Обновляем страницу для получения актуальных данных"):
            driver.refresh()

        with allure.step("Считываем начальные значения счетчиков"):
            page = OrderFeedPage(driver)
            initial_total = page.get_total_orders_all_time()
            initial_today = page.get_total_orders_today()

        with allure.step("Создаем заказ через API"):
            email, password, token = create_user_api
            r = requests.get(f"{API_URL}ingredients")
            r.raise_for_status()
            ingredients_data = r.json()["data"]
            ingredient_ids = [ingredients_data[0]["_id"], ingredients_data[1]["_id"]]
            payload = {"ingredients": ingredient_ids}
            headers = {"Authorization": token}
            r = requests.post(f"{API_URL}orders", json=payload, headers=headers)
            r.raise_for_status()

        with allure.step("Обновляем страницу и ждем увеличения счетчиков"):
            driver.refresh()
            WebDriverWait(driver, 20).until(
                        lambda d: (
                            page.get_total_orders_all_time() > initial_total and
                            page.get_total_orders_today() > initial_today
                        )
                    )
        with allure.step("Проверяем, что значения счетчиков увеличились"):
            new_total = page.get_total_orders_all_time()
            new_today = page.get_total_orders_today()
            assert new_total > initial_total, "Счётчик 'за всё время' не увеличился"
            assert new_today > initial_today, "Счётчик 'за сегодня' не увеличился"

    @allure.title("После оформления заказа его номер появляется в разделе 'В работе'")
    def test_order_and_check_order_number_in_progress(self, login_user, driver):
        driver = login_user
        browser_name = driver.capabilities['browserName'].lower()
        if 'firefox' in browser_name:
            pytest.skip("Drag-and-drop в Firefox не поддерживается, проверка только в Chrome")

        page = MainPage(driver)

        with allure.step("Кликаем на 'Конструктор'"):
            page.click_constructor()

        with allure.step("Находим первую булочку и верхнюю зону конструктора"):
            first_bun = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.FIRST_INGREDIENT))
            top_target = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_TOP_BUN))

        with allure.step("Перетаскиваем булочку в верхнюю зону"):
            page.drag_bun_to_constructor(first_bun, top_target)

        with allure.step("Кликаем на кнопку 'Оформить заказ'"):
            page.click_place_order()
        
        with allure.step("Ждём появления модального окна и реального номера заказа"):
            order_number = page.get_order_number_from_modal()
            print(f"[DEBUG] Номер заказа в модалке: {order_number}")
            order_number_str = "0" + str(order_number)
            print(f"[DEBUG] Преобразованный номер заказа для сравнения: {order_number_str}")

        with allure.step("Закрываем модальное окно"):
            page.close_modal()

        with allure.step("Переходим на ленту заказов"):
            page.click_feed()

        order_feed_page = OrderFeedPage(driver)

        with allure.step("Снимаем номера заказов 'В работе'"):
            in_progress_numbers = order_feed_page.get_in_progress_orders_numbers()
            print(f"[DEBUG] Номера заказов 'В работе': {in_progress_numbers}")

        with allure.step("Проверяем, что новый заказ появился в 'В работе'"):
            assert order_number_str in in_progress_numbers, f"Заказ {order_number_str} не найден в 'В работе'"