import allure
import pytest

from demo_accounts import DEMO_PASSWORD, LOCKED_USER, STANDARD_USER
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@allure.feature("Авторизация")
class TestLogin:
    @allure.story("Статус аккаунта")
    @allure.title("Вход пользователя ({param_id})")
    @pytest.mark.parametrize(
        ("username", "password", "expected_success"),
        [
            pytest.param(STANDARD_USER, DEMO_PASSWORD, True, id="standard-user"),
            pytest.param(LOCKED_USER, DEMO_PASSWORD, False, id="locked-out-user"),
        ],
    )
    def test_login_by_account_state(self, driver, username, password, expected_success):
        page = LoginPage(driver)
        page.open()
        page.login(username, password)

        if expected_success:
            InventoryPage(driver).wait_loaded()
        else:
            with allure.step("Проверить сообщение о блокировке"):
                assert page.error_text() == "Epic sadface: Sorry, this user has been locked out."
                assert page.is_open()

    @allure.story("Неверные данные")
    @allure.title("Вход с неверным паролем")
    def test_invalid_password(self, driver):
        page = LoginPage(driver)
        page.open()
        page.login(STANDARD_USER, "wrong_password")

        with allure.step("Проверить сообщение о неверном пароле"):
            assert page.error_text() == (
                "Epic sadface: Username and password do not match any user in this service"
            )
            assert page.is_open()
