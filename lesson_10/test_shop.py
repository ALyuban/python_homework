import allure
import pytest
from lesson_10.shop_page import LoginPage, InventoryPage, CartPage, CheckoutPage


@allure.feature("Shop")
@allure.story("Checkout Process")
@allure.title("Полный цикл покупки товара в SauceDemo")
@allure.description("Тест проверяет добавление нескольких товаров в корзину и успешное оформление заказа.")
@allure.severity(allure.severity_level.CRITICAL)
def test_sauce_demo_purchase(driver):
    """
    Тестовый сценарий:
    1. Авторизация.
    2. Добавление трех разных товаров в корзину.
    3. Переход в корзину и нажатие Checkout.
    4. Заполнение данных покупателя.
    5. Проверка итоговой суммы заказа.
    """


    # Инициализация объектов страниц
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)


    with allure.step("Авторизоваться на сайте"):
        login_page.open()
        login_page.login("standard_user", "secret_sauce")


    with allure.step("Добавить товары в корзину (backpack, tshirt, onesie)"):
        inventory_page.add_to_cart("backpack")
        inventory_page.add_to_cart("tshirt")
        inventory_page.add_to_cart("onesie")


    with allure.step("Перейти в корзину"):
        inventory_page.go_to_cart()


    with allure.step("Нажать кнопку Checkout"):
        cart_page.click_checkout()


    with allure.step("Заполнить форму оформления заказа (Anna Lyuban, 440068)"):
        checkout_page.fill_form("Anna", "Lyuban", "440068")


    with allure.step("Проверить итоговую стоимость"):
        actual_total = checkout_page.get_total_text()
        expected_total = "Total: $58.29"


        # Сравниваем фактический результат с ожидаемым
        assert actual_total == expected_total, (
            f"Ошибка! Ожидалось '{expected_total}', но фактически получено: '{actual_total}'"
        )