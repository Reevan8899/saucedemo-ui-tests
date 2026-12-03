from urllib.parse import urlsplit

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class InventoryPage(BasePage):
    PATH = "/inventory.html"
    INVENTORY_ITEM = (By.CLASS_NAME, "inventory_item")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    REMOVE_BACKPACK = (By.ID, "remove-sauce-labs-backpack")

    @allure.step("Дождаться каталога товаров")
    def wait_loaded(self) -> None:
        self.wait.until(lambda driver: urlsplit(driver.current_url).path == self.PATH)
        self.find_visible(self.INVENTORY_ITEM)

    @allure.step("Добавить рюкзак Sauce Labs в корзину")
    def add_backpack(self) -> None:
        self.click(self.ADD_BACKPACK)

    @allure.step("Удалить рюкзак Sauce Labs из корзины")
    def remove_backpack(self) -> None:
        self.click(self.REMOVE_BACKPACK)

    def cart_count(self) -> int:
        return int(self.get_text(self.CART_BADGE))

    def wait_for_empty_cart(self) -> None:
        self.wait.until(EC.invisibility_of_element_located(self.CART_BADGE))

    def add_button_text(self) -> str:
        return self.get_text(self.ADD_BACKPACK)
