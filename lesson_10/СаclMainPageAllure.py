from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

class CalcMainPage:
    def __init__(self, driver):
        """
        Конструктор класса CalcMainPage.
        Исправлено: добавлено __ перед init.
        """
        self.driver = driver
        # Создаем объект ожидания с таймаутом 10 секунд (запас на выполнение операции)
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открытие страницы калькулятора")
    def open(self):
        """
        Открывает страницу калькулятора.
        """
        self.driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

    # Метод set_delay УДАЛЕН, так как он нарушает требования задания

    @allure.step("Нажатие кнопки '{button}'")
    def click_button(self, button):
        """
        Нажимает на кнопку калькулятора.
        """
        self.driver.find_element(
            By.XPATH, f"//span[text()='{button}']").click()

    @allure.step("Нажатие кнопок: {buttons}")
    def click_buttons(self, buttons):
        """
        Нажимает на несколько кнопок калькулятора по очереди.
        """
        for button in buttons:
            self.click_button(button)

    @allure.step("Ожидание результата '{expected_result}'")
    def wait_for_result(self, expected_result):
        """
        Ожидает появления ожидаемого результата на экране калькулятора.
        Исправлено: удален параметр delay. Теперь используется self.wait (Explicit Wait).
        """
        # Используем уже созданный в __init__ объект self.wait
        self.wait.until(
            EC.text_to_be_present_in_element((By.CLASS_NAME, "screen"), expected_result)
        )

    @allure.step("Получение результата с экрана калькулятора")
    def get_result(self):
        """
        Возвращает текущий результат с экрана калькулятора.
        """
        return self.driver.find_element(By.CLASS_NAME, "screen").text
        