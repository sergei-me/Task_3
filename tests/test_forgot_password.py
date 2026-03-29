import allure

class TestPasswordRecovery:

    @allure.title("Переход на страницу восстановления пароля")
    def test_go_to_forgot_password_page(self, forgot_password_page):
        assert forgot_password_page.is_page_opened(), "Страница восстановления не открылась"

    @allure.title("Ввод email и клик 'Восстановить'")
    def test_submit_password_recovery(self, forgot_password_page):
        forgot_password_page.enter_email("test@example.com")
        forgot_password_page.click_recover_button()
        assert forgot_password_page.is_confirm_form_visible(), "Форма подтверждения не появилась"

    @allure.title("Поле пароля подсвечивается при клике на глаз")
    def test_password_field_highlight_on_eye_click(self, forgot_password_page):
        forgot_password_page.enter_email("test@example.com")
        forgot_password_page.click_recover_button()
        forgot_password_page.click_eye_icon()
        assert forgot_password_page.is_password_field_active(), "Поле password не подсветилось"
