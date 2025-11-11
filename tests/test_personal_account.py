import allure
from pages.main_page import MainPage

class TestPersonalAccount:

    @allure.title("Переход в личный кабинет по клику на кнопку 'Личный кабинет'")
    def test_go_to_personal_account(self, driver, login_user):
        account_page = MainPage(driver).go_to_profile()
        assert account_page.is_profile_page_open(), "Страница личного кабинета не открылась"

    @allure.title("Переход в 'Историю заказов' из личного кабинета")
    def test_go_to_order_history(self, driver, login_user):
        account_page = MainPage(driver).go_to_profile().go_to_order_history()
        assert account_page.is_order_history_open(), "История заказов не открылась"

    @allure.title("Выход из аккаунта из личного кабинета")
    def test_logout(self, driver, login_user):
        login_page = MainPage(driver).go_to_profile().logout()
        login_page.wait_until_page_opened()
        assert login_page.is_login_page_open(), "Страница авторизации не открылась"
