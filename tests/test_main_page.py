import pytest
import allure
from pages.main_page import MainPage

class TestMainPage:

    @allure.title("Переход по клику на 'Конструктор'")
    def test_go_to_constructor(self, login_user):
        page = MainPage(login_user)

        with allure.step("Кликаем на 'Лента заказов'"):
            page.go_to_feed()

        with allure.step("Кликаем на 'Конструктор'"):
            page.go_to_constructor()

        with allure.step("Проверяем, что конструктор активен"):
            assert page.is_category_active("Булки"), "Конструктор неактивен"

    @allure.title("Переход по клику на 'Лента заказов'")
    def test_go_to_feed(self, login_user):
        page = MainPage(login_user)

        with allure.step("Переходим на ленту заказов"):
            page.go_to_feed()
        
        with allure.step("Проверяем переход на /feed"):
            assert "/feed" in page.driver.current_url

    @allure.title("Открытие модального окна ингредиента")
    def test_open_ingredient_modal(self, login_user):
        page = MainPage(login_user)

        with allure.step("Переходим на 'Конструктор'"):
            page.go_to_constructor()

        with allure.step("Кликаем на первый ингредиент"):
            page.add_first_ingredient()

        with allure.step("Проверяем, что модальное окно открыто"):
            assert page.get_ingredient_modal_title() != ""

    @allure.title("Закрытие модального окна ингредиента")
    def test_close_ingredient_modal(self, login_user):
        page = MainPage(login_user)

        with allure.step("Переходим на 'Конструктор'"):
            page.go_to_constructor()

        with allure.step("Открываем модальное окно ингредиента"):
            page.add_first_ingredient()

        with allure.step("Закрываем модальное окно ингредиента"):
            closed = page.close_ingredient_modal()
            assert closed, "Модальное окно ингредиента не закрылось"


    @allure.title("Увеличение каунтера ингредиента при добавлении через drag-and-drop")
    def test_ingredient_counter_drag_and_drop(self, login_user):
        driver = login_user
        browser_name = driver.capabilities['browserName'].lower()
        if 'firefox' in browser_name:
            pytest.skip("Drag-and-drop в Firefox не поддерживается")

        page = MainPage(driver)

        with allure.step("Переходим на 'Конструктор'"):
            page.go_to_constructor()
        
        with allure.step("Считываем начальное значение каунтера"):
            initial_count = page.get_ingredient_counter()

        with allure.step("Перетаскиваем первую булочку в конструктор"):
            page.drag_bun_to_constructor()

        with allure.step("Считываем обновленное значение каунтера"):
            updated_count = page.get_ingredient_counter()

        with allure.step("Проверяем, что каунтер увеличился на 2 (верх + низ)"):
            assert updated_count == initial_count + 2, f"Ожидалось увеличение на 2, получили {updated_count - initial_count}"

    @allure.title("Оформление заказа для залогиненного пользователя")
    def test_place_order(self, login_user):
        driver = login_user
        browser_name = driver.capabilities['browserName'].lower()
        if 'firefox' in browser_name:
            pytest.skip("Drag-and-drop в Firefox не поддерживается")
        page = MainPage(login_user)

        with allure.step("Переходим на 'Конструктор'"):
            page.go_to_constructor()

        with allure.step("Перетаскиваем первую булочку в верхнюю зону конструктора"):
            page.drag_bun_to_constructor()

        with allure.step("Оформляем заказ"):
            page.click_place_order()
            order_number = page.get_order_number_from_modal()
            allure.attach(str(order_number), name="Номер заказа", attachment_type=allure.attachment_type.TEXT)

        with allure.step("Проверяем номер заказа в модальном окне"):
            assert order_number.isdigit(), f"Номер заказа некорректен: {order_number}"
