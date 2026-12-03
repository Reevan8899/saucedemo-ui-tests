from urllib.parse import urlsplit

import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    @allure.step("Открыть форму входа SauceDemo")
    def open(self) -> None:
        self.open_url(self.URL)

    def login(self, username: str, password: str) -> None:
        with allure.step(f"Войти как {username}"):
            self.fill(self.USERNAME_INPUT, username)
            self.fill(self.PASSWORD_INPUT, password)
            self.click(self.LOGIN_BUTTON)

    def error_text(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)

    def is_open(self) -> bool:
        return urlsplit(self.driver.current_url).path == urlsplit(self.URL).path
