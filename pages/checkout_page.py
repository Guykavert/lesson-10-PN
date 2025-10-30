from selenium.webdriver.common.by import By
import allure


class CheckoutPage:
    """Page Object для страницы оформления заказа Saucedemo."""

    def __init__(self, driver):
        """
        Инициализация страницы оформления заказа.
        
        Args:
            driver: WebDriver instance
        """
        self.driver = driver
        self.first_name_input = (By.ID, "first-name")
        self.last_name_input = (By.ID, "last-name")
        self.postal_code_input = (By.ID, "postal-code")
        self.continue_button = (By.ID, "continue")
        self.total_amount = (By.CLASS_NAME, "summary_total_label")

    @allure.step("Заполнить информацию для оформления заказа")
    def fill_checkout_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        """
        Заполняет информацию для оформления заказа.
        
        Args:
            first_name: Имя покупателя
            last_name: Фамилия покупателя
            postal_code: Почтовый индекс
        """
        self.driver.find_element(*self.first_name_input).send_keys(first_name)
        self.driver.find_element(*self.last_name_input).send_keys(last_name)
        self.driver.find_element(*self.postal_code_input).send_keys(postal_code)
        self.driver.find_element(*self.continue_button).click()

    @allure.step("Получить итоговую сумму заказа")
    def get_total_amount(self) -> str:
        """
        Получает итоговую сумму заказа.
        
        Returns:
            str: Текст с итоговой суммой
        """
        total_text = self.driver.find_element(*self.total_amount).text
        return total_text
