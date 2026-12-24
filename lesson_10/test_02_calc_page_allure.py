import pytest
from selenium import webdriver
from СаclMainPageAllure import CalcMainPage
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    """
    Фикстура для инициализации и завершения работы драйвера.
    """
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.mark.parametrize(
    "num1, operation, num2, expected_result",
    [
        ("7", "+", "8", "15"),
        ("9", "-", "3", "6"),
        ("4", "x", "5", "20"),
        ("8", "÷", "2", "4"),
    ],
)
@allure.title("Тестирование калькулятора: {num1} {operation} {num2} "
              "= {expected_result}")
@allure.description("Тест проверяет корректность работу калькулятора "
                    "с различными операциями.")
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.CRITICAL)
def test_calculator_flow(driver, num1, operation, num2, expected_result):
    """
    Тест проверяет работу калькулятора с использованием явных ожиданий (Explicit Waits)
    вместо жестких задержек (sleep).
    """
    main_page = CalcMainPage(driver)

    with allure.step("Открытие страницы калькулятора"):
        main_page.open()

    with allure.step(f"Нажатие кнопок: {num1}, {operation}, {num2}, '='"):
        main_page.click_buttons([num1, operation, num2, "="])

    with allure.step(f"Ожидание появления результата: {expected_result}"):
        # Вместо sleep мы используем явное ожидание появления текста
        # Предполагается, что внутри main_page.wait_for_result реализован WebDriverWait
        main_page.wait_for_result(expected_result)

    with allure.step("Проверка результата"):
        actual_result = main_page.get_result()
        assert actual_result == expected_result, \
            (f"Ожидаемый результат: {expected_result}, "
             f"но получен: {actual_result}")
             