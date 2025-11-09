import allure
from pages.main_page import MainPage
from pages.personal_account_page import PersonalAccountPage


class TestPersonalAccount:

    @allure.title("Переход в личный кабинет по клику на кнопку 'Личный кабинет'")
    def test_go_to_personal_account(self, driver, login_user):
        main = MainPage(driver)
        account = PersonalAccountPage(driver)

        with allure.step("Переходим в личный кабинет"):
            main.go_to_personal_account()

        with allure.step("Проверяем, что страница аккаунта открылась"):
            assert account.is_profile_page_opened(), "Страница личного кабинета не открылась"


    @allure.title("Переход в 'Историю заказов' из личного кабинета")
    def test_go_to_order_history(self, driver, login_user):
        main = MainPage(driver)
        account = PersonalAccountPage(driver)

        with allure.step("Переходим в личный кабинет"):
            main.go_to_personal_account()

        with allure.step("Переходим в Историю заказов"):
            account.click_order_history()

        with allure.step("Проверяем, что история заказов открылась"):
            assert account.is_order_history_opened(), "История заказов не открылась"


    @allure.title("Выход из аккаунта из личного кабинета")
    def test_logout(self, driver, login_user):
        main = MainPage(driver)
        account = PersonalAccountPage(driver)

        with allure.step("Переходим в личный кабинет"):
            main.go_to_personal_account()

        with allure.step("Делаем выход из аккаунта"):
            account.click_logout()

        with allure.step("Проверяем, что вернулись на страницу логина"):
            print("Current URL after logout:", driver.current_url)
            assert account.is_login_page_opened(), "Страница авторизации не открылась"
