from selenium.webdriver.common.by import By
import allure


class CartPage:
    """Page Object для страницы корзины Saucedemo."""

    def __init__(self, driver):
        """
        Инициализация страницы корзины.
        
        Args:
            driver: WebDriver instance
        """
        self.driver = driver
        self.checkout_button = (By.ID, "checkout")

    @allure.step("Начать оформление заказа")
    def proceed_to_checkout(self) -> None:
        """Начинает процесс оформления заказа."""
        self.driver.find_element(*self.checkout_button).click()
