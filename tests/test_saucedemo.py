import allure
import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@allure.feature("Интернет-магазин Saucedemo")
@allure.severity(allure.severity_level.CRITICAL)
class TestSauceDemo:
    """Тесты для интернет-магазина Saucedemo."""

    @allure.title("Полный цикл покупки товаров")
    @allure.description("Тест проверяет полный процесс покупки товаров в интернет-магазине")
    def test_complete_purchase_flow(self, driver):
        with allure.step("Инициализация всех страниц приложения"):
            login_page = LoginPage(driver)
            products_page = ProductsPage(driver)
            cart_page = CartPage(driver)
            checkout_page = CheckoutPage(driver)

        with allure.step("Авторизация в системе"):
            login_page.open()
            login_page.login("standard_user", "secret_sauce")

        with allure.step("Добавление товаров в корзину"):
            products_page.add_product_to_cart("Sauce Labs Backpack")
            products_page.add_product_to_cart("Sauce Labs Bolt T-Shirt")
            products_page.add_product_to_cart("Sauce Labs Onesie")

        with allure.step("Оформление заказа"):
            products_page.go_to_cart()
            cart_page.proceed_to_checkout()
            checkout_page.fill_checkout_info("John", "Doe", "12345")

        with allure.step("Проверка итоговой суммы заказа"):
            total_text = checkout_page.get_total_amount()
            with allure.step("Убедиться, что итоговая сумма равна $58.29"):
                assert "58.29" in total_text, f"Ожидалась сумма $58.29, но получено {total_text}"
