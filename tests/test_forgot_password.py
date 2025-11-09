import allure
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.main_page import MainPage

class TestPasswordRecovery:

    @allure.title("Переход на страницу восстановления пароля")
    def test_go_to_forgot_password_page(self, driver):
        main = MainPage(driver)
        login = LoginPage(driver)

        with allure.step("Переходим на страницу авторизации"):
            main.go_to_login_page()

        with allure.step("Кликаем 'Восстановить пароль'"):
            login.click_forgot_password()

        forgot = ForgotPasswordPage(driver)

        with allure.step("Проверяем, что форма восстановления видна"):
            assert forgot.is_page_opened(), "Страница восстановления не открылась"


    @allure.title("Ввод email и клик 'Восстановить'")
    def test_submit_password_recovery(self, driver):
        main = MainPage(driver)
        login = LoginPage(driver)

        with allure.step("Переходим на страницу авторизации"):
            main.go_to_login_page()

        with allure.step("Открываем восстановление пароля"):
            login.click_forgot_password()

        forgot = ForgotPasswordPage(driver)

        with allure.step("Вводим email"):
            forgot.enter_email("test@example.com")

        with allure.step("Жмём 'Восстановить'"):
            forgot.click_recover_button()

        with allure.step("Проверяем, что появилось поле нового пароля"):
            assert forgot.is_confirm_form_visible(), "Форма подтверждения не появилась"


    @allure.title("Поле пароля подсвечивается при клике на глаз")
    def test_password_field_highlight_on_eye_click(self, driver):
        main = MainPage(driver)
        login = LoginPage(driver)
        forgot = ForgotPasswordPage(driver)

        with allure.step("Переходим на страницу авторизации"):
            main.go_to_login_page()

        with allure.step("Открываем восстановление"):
            login.click_forgot_password()

        with allure.step("Вводим email и отправляем форму"):
            forgot.enter_email("test@example.com")
            forgot.click_recover_button()

        with allure.step("Кликаем по кнопке показа пароля"):
            forgot.click_eye_icon()

        with allure.step("Проверяем подсветку поля пароля"):
            assert forgot.is_password_field_active(), "Поле password не подсветилось"
