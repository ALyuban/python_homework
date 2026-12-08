from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    """Класс, описывающий страницу авторизации SauceDemo."""

    def __init__(self, driver):
        """
        Инициализация страницы.
        :param driver: WebDriver — объект драйвера.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.url = "https://www.saucedemo.com/"
        self.username_field = (By.ID, "user-name")
        self.password_field = (By.ID, "password")
        self.login_button = (By.ID, "login-button")

    def open(self) -> None:
        """Открывает страницу логина."""
        self.driver.get(self.url)

    def login(self, username: str, password: str) -> None:
        """Выполняет вход в систему."""
        self.wait.until(EC.presence_of_element_located(self.username_field)).send_keys(username)
        self.driver.find_element(*self.password_field).send_keys(password)
        self.driver.find_element(*self.login_button).click()


class InventoryPage:
    """Класс, описывающий страницу каталога товаров."""

    def __init__(self, driver):
        """
        Инициализация страницы.
        :param driver: WebDriver — объект драйвера.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.add_backpack = (By.ID, "add-to-cart-sauce-labs-backpack")
        self.add_tshirt = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
        self.add_onesie = (By.ID, "add-to-cart-sauce-labs-onesie")
        self.cart_link = (By.CLASS_NAME, "shopping_cart_link")

    def add_to_cart(self, item_type: str) -> None:
        """
        Добавляет товар в корзину по его типу.
        :param item_type: str — тип товара ('backpack', 'tshirt' или 'onesie').
        """
        mapping = {
            "backpack": self.add_backpack,
            "tshirt": self.add_tshirt,
            "onesie": self.add_onesie
        }

        if item_type in mapping:
            element = self.wait.until(EC.element_to_be_clickable(mapping[item_type]))
            element.click()
        else:
            raise ValueError(f"Неизвестный тип товара: {item_type}")

    def go_to_cart(self) -> None:
        """Переходит на страницу корзины."""
        self.wait.until(EC.element_to_be_clickable(self.cart_link)).click()


class CartPage:
    """Класс, описывающий страницу корзины."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.checkout_button = (By.ID, "checkout")

    def click_checkout(self) -> None:
        """Нажимает кнопку оформления заказа (Checkout)."""
        self.wait.until(EC.element_to_be_clickable(self.checkout_button)).click()


class CheckoutPage:
    """Класс, описывающий страницу оформления заказа."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.first_name = (By.ID, "first-name")
        self.last_name = (By.ID, "last-name")
        self.postal_code = (By.ID, "postal-code")
        self.continue_button = (By.ID, "continue")
        self.total_label = (By.CLASS_NAME, "summary_total_label")

    def fill_form(self, fname: str, lname: str, zip_code: str) -> None:
        """
        Заполняет форму данных покупателя.
        :param fname: str — имя.
        :param lname: str — фамилия.
        :param zip_code: str — почтовый индекс.
        """
        self.wait.until(EC.visibility_of_element_located(self.first_name)).send_keys(fname)
        self.driver.find_element(*self.last_name).send_keys(lname)
        self.driver.find_element(*self.postal_code).send_keys(zip_code)
        self.driver.find_element(*self.continue_button).click()
        def get_total_text(self) -> str: 
            """ Возвращает текст итоговой стоимости со страницы. :return: str — текст итоговой суммы. """ 
            element = self.wait.until(EC.visibility_of_element_located(self.total_label)) 
            return element.text
