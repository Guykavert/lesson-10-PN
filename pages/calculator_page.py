from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import allure


class CalculatorPage:
    """Page Object для страницы калькулятора с задержкой."""

    def __init__(self, driver):
        """
        Инициализация страницы калькулятора.
        
        Args:
            driver: WebDriver instance
        """
        self.driver = driver
        self.url = "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"
        self.delay_input = (By.CSS_SELECTOR, "#delay")
        self.result_display = (By.CSS_SELECTOR, ".screen")
        self.buttons = {
            '7': (By.XPATH, "//span[text()='7']"),
            '8': (By.XPATH, "//span[text()='8']"),
            '+': (By.XPATH, "//span[text()='+']"),
            '=': (By.XPATH, "//span[text()='=']")
        }

    @allure.step("Открыть страницу калькулятора")
    def open(self) -> None:
        """Открывает страницу калькулятора."""
        self.driver.get(self.url)

    @allure.step("Установить задержку калькулятора: {delay_value} секунд")
    def set_delay(self, delay_value: int) -> None:
        """
        Устанавливает значение задержки калькулятора.
        
        Args:
            delay_value: Значение задержки в секундах
        """
        delay_field = self.driver.find_element(*self.delay_input)
        delay_field.clear()
        delay_field.send_keys(str(delay_value))

    @allure.step("Нажать кнопку калькулятора: '{button}'")
    def click_button(self, button: str) -> None:
        """
        Нажимает указанную кнопку калькулятора.
        
        Args:
            button: Символ кнопки ('7', '8', '+', '=')
        """
        button_element = self.driver.find_element(*self.buttons[button])
        button_element.click()

    @allure.step("Получить результат вычисления (таймаут: {timeout} секунд)")
    def get_result(self, timeout: int = 50) -> str:
        """
        Ожидает и возвращает результат вычислений.
        
        Args:
            timeout: Максимальное время ожидания в секундах
            
        Returns:
            str: Текст результата вычислений
        """
        wait = WebDriverWait(self.driver, timeout)
        wait.until(
            lambda driver: driver.find_element(*self.result_display).text == "15"
        )
        return self.driver.find_element(*self.result_display).text
