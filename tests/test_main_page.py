import pytest
import allure
from pages.main_page import MainPage
from locators.main_page_locators import MainPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestMainPage:

    @allure.title("Переход по клику на 'Конструктор'")
    def test_go_to_constructor(self, login_user):
        page = MainPage(login_user)

        with allure.step("Кликаем на 'Лента заказов'"):
            page.click_feed()

        with allure.step("Кликаем на 'Конструктор'"):
            page.click_constructor()

        with allure.step("Проверяем, что конструктор активен"):
            assert page.is_category_active("Булки"), "Конструктор неактивен"

    
    @allure.title("Переход по клику на 'Лента заказов'")
    def test_go_to_feed(self, login_user):
        page = MainPage(login_user)

        with allure.step("Кликаем на 'Лента заказов'"):
            page.click_feed()
        
        with allure.step("Проверяем переход на /feed"):
            assert "/feed" in login_user.current_url

    
    @allure.title("Открытие модального окна ингредиента")
    def test_open_ingredient_modal(self, login_user):
        page = MainPage(login_user)

        with allure.step("Кликаем на 'Конструктор'"):
            page.click_constructor()

        with allure.step("Кликаем на первый ингредиент"):
            page.click_first_ingredient()

        with allure.step("Проверяем, что модальное окно открыто"):
            assert page.get_ingredient_modal_title() != ""

    
    @allure.title("Закрытие модального окна ингредиента")
    def test_close_ingredient_modal(self, login_user):
        page = MainPage(login_user)

        with allure.step("Кликаем на 'Конструктор'"):
            page.click_constructor()

        with allure.step("Кликаем на первый ингредиент"):
            page.click_first_ingredient()

        with allure.step("Закрываем модальное окно"):
            page.close_modal()

        with allure.step("Проверяем, что модальное окно закрыто"):
            assert page.wait_modal_closed(), "Модальное окно не закрылось"

    
    @allure.title("Увеличение каунтера ингредиента при добавлении через drag-and-drop")
    def test_ingredient_counter_drag_and_drop(self, login_user):
        driver = login_user
        browser_name = driver.capabilities['browserName'].lower()
        if 'firefox' in browser_name:
            pytest.skip("Drag-and-drop в Firefox не поддерживается, проверка только в Chrome")

        page = MainPage(driver)

        with allure.step("Кликаем на 'Конструктор'"):
            page.click_constructor()
        
        with allure.step("Считываем начальное значение каунтера"):
            initial_count = int(page.get_text(MainPageLocators.INGREDIENT_COUNTER) or "0")

        with allure.step("Находим первую булочку и верхнюю зону конструктора"):
            first_bun = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.FIRST_INGREDIENT))
            top_target = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_TOP_BUN))

        with allure.step("Перетаскиваем булочку в верхнюю зону"):
            page.drag_bun_to_constructor(first_bun, top_target)

        with allure.step("Считываем обновленное значение каунтера"):
            updated_count = int(page.get_text(MainPageLocators.INGREDIENT_COUNTER) or "0")

        with allure.step("Проверяем, что каунтер увеличился на 2 (верх + низ)"):
            expected_increment = 2
            assert updated_count == initial_count + expected_increment, f"Ожидалось увеличение на {expected_increment}, но получили {updated_count - initial_count}"

    
    @allure.title("Оформление заказа для залогиненного пользователя")
    def test_place_order(self, login_user, driver):
        page = MainPage(login_user)

        with allure.step("Кликаем на 'Конструктор'"):
            page.click_constructor()

        with allure.step("Кликаем на кнопку 'Оформить заказ'"):
            page.click_place_order()
        
        with allure.step("Ждём появления модального окна с заказом"):
            wait = WebDriverWait(driver, 10)
            modal = wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_MODAL))

        with allure.step("Проверяем, что в модальном окне есть номер заказа"):
            order_number = modal.find_element(*MainPageLocators.ORDER_NUMBER).text
            assert order_number.isdigit(), f"Номер заказа некорректен: {order_number}"
