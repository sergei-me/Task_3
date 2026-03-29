import allure
import pytest
import requests
from pages.order_feed_page import OrderFeedPage
from pages.main_page import MainPage
from pages.personal_account_page import PersonalAccountPage
from config import API_URL


class TestOrderFeed:

    @allure.title("Открытие всплывающего окна с деталями заказа при клике на заказ")
    def test_order_modal_opens_on_click(self, login_user):
        driver = login_user

        main_page = MainPage(driver)
        feed_page = OrderFeedPage(driver)
        
        with allure.step("Переходим в ленту заказов"):
            main_page.go_to_feed()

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

        with allure.step("Переходим в личный кабинет и получаем номера заказов"):
            main_page.go_to_profile()
            user_orders = personal_account_page.get_user_orders()

        with allure.step("Открываем ленту заказов и собираем все номера"):
            main_page.go_to_feed()
            feed_orders = feed_page.get_all_orders_numbers()

        with allure.step("Проверяем, что хотя бы один заказ пользователя есть в ленте"):
            assert any(order in feed_orders for order in user_orders), "Заказ пользователя не найден в ленте"

    @allure.title("Счётчики 'Выполнено за всё время' и 'Выполнено за сегодня' увеличиваются после нового заказа")
    def test_orders_counters_increases(self, driver, login_user, create_user_api):
        main_page = MainPage(driver)
        feed_page = OrderFeedPage(driver)

        with allure.step("Переходим в ленту заказов"):
            main_page.go_to_feed()

        with allure.step("Считываем начальные значения счетчиков"):
            initial_total = feed_page.get_total_orders_all_time()
            initial_today = feed_page.get_total_orders_today()

        with allure.step("Создаем заказ через API"):
            email, password, token = create_user_api
            r = requests.get(f"{API_URL}ingredients")
            r.raise_for_status()
            ingredients = [i["_id"] for i in r.json()["data"][:2]]
            r = requests.post(f"{API_URL}orders", json={"ingredients": ingredients}, headers={"Authorization": token})
            r.raise_for_status()

        with allure.step("Обновляем страницу и ждем увеличения счетчиков"):
            driver.refresh()
            feed_page.wait_for_counters_to_update(initial_total, initial_today)

        with allure.step("Проверяем, что значения счетчиков увеличились"):
            assert feed_page.get_total_orders_all_time() > initial_total
            assert feed_page.get_total_orders_today() > initial_today

    @allure.title("После оформления заказа его номер появляется в разделе 'В работе'")
    def test_order_and_check_order_number_in_progress(self, login_user, driver):
        driver = login_user
        browser_name = driver.capabilities['browserName'].lower()
        if 'firefox' in browser_name:
            pytest.skip("Drag-and-drop в Firefox не поддерживается, проверка только в Chrome")

        main_page = MainPage(driver)
        feed_page = OrderFeedPage(driver)

        with allure.step("Кликаем на 'Конструктор'"):
            main_page.go_to_constructor()

        with allure.step("Перетаскиваем первую булочку в верхнюю зону конструктора"):
            main_page.drag_bun_to_constructor()

        with allure.step("Оформляем заказ"):
            main_page.click_place_order()
            order_number = main_page.get_order_number_from_modal()
            order_number_str = str(order_number).zfill(7)

        with allure.step("Закрываем модальное окно"):
            feed_page.close_order_modal()

        with allure.step("Переходим на ленту заказов"):
            main_page.go_to_feed()

        with allure.step("Проверяем, что новый заказ появился в 'В работе'"):
            assert feed_page.wait_for_order_in_progress(order_number_str), f"Заказ {order_number_str} не найден в 'В работе'"