import allure


@allure.feature("Корзина товаров")
@allure.story("Управление товарами")
class TestCart:
    @allure.title("Добавление рюкзака в корзину")
    def test_add_item_to_cart(self, inventory):
        inventory.add_backpack()

        with allure.step("Проверить счётчик корзины"):
            count = inventory.cart_count()
            allure.attach(str(count), "Значение счётчика", allure.attachment_type.TEXT)
            assert count == 1

    @allure.title("Удаление рюкзака из корзины")
    def test_remove_item_from_cart(self, inventory):
        inventory.add_backpack()
        assert inventory.cart_count() == 1
        inventory.remove_backpack()

        with allure.step("Подтвердить, что корзина пуста"):
            inventory.wait_for_empty_cart()
            button_text = inventory.add_button_text()
            allure.attach(button_text, "Текст кнопки товара", allure.attachment_type.TEXT)
            assert button_text == "Add to cart"
