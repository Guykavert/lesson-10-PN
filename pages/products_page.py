from selenium.webdriver.common.by import By
import allure


class ProductsPage:
    """Page Object для страницы товаров Saucedemo."""

    def __init__(self, driver):
        """
        Инициализация страницы товаров.
        
        Args:
            driver: WebDriver instance
        """
        self.driver = driver
        self.product_add_buttons = {
            "Sauce Labs Backpack": (By.ID, "add-to-cart-sauce-labs-backpack"),
            "Sauce Labs Bolt T-Shirt": (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt"),
            "Sauce Labs Onesie": (By.ID, "add-to-cart-sauce-labs-onesie")
        }
        self.cart_button = (By.CLASS_NAME, "shopping_cart_link")

    @allure.step("Добавить товар в корзину: {product_name}")
    def add_product_to_cart(self, product_name: str) -> None:
        """
        Добавляет товар в корзину.
        
        Args:
            product_name: Название товара для добавления
        """
        add_button = self.driver.find_element(*self.product_add_buttons[product_name])
        add_button.click()

    @allure.step("Перейти в корзину")
    def go_to_cart(self) -> None:
        """Переходит на страницу корзины."""
        self.driver.find_element(*self.cart_button).click()
