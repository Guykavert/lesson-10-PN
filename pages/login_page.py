from selenium.webdriver.common.by import By
import allure


class LoginPage:
    """Page Object для страницы авторизации Saucedemo."""

    def __init__(self, driver):
        """
        Инициализация страницы авторизации.
        
        Args:
            driver: WebDriver instance
        """
        self.driver = driver
        self.url = "https://www.saucedemo.com/"
        self.username_input = (By.ID, "user-name")
        self.password_input = (By.ID, "password")
        self.login_button = (By.ID, "login-button")

    @allure.step("Открыть страницу авторизации")
    def open(self) -> None:
        """Открывает страницу авторизации."""
        self.driver.get(self.url)

    @allure.step("Выполнить авторизацию пользователем: {username}")
    def login(self, username: str, password: str) -> None:
        """
        Выполняет авторизацию пользователя.
        
        Args:
            username: Логин пользователя
            password: Пароль пользователя
        """
        self.driver.find_element(*self.username_input).send_keys(username)
        self.driver.find_element(*self.password_input).send_keys(password)
        self.driver.find_element(*self.login_button).click()
