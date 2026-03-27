import allure
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@allure.feature("Интернет-магазин")
@allure.severity(allure.severity_level.CRITICAL)
class TestSauceDemo:
    @allure.title("Полный цикл покупки в магазине")
    @allure.description("Добавление товаров в корзину и оформление заказа")
    def test_complete_purchase_flow(self, driver):
        with allure.step("Инициализация страниц"):
            login_page = LoginPage(driver)
            products_page = ProductsPage(driver)
            cart_page = CartPage(driver)
            checkout_page = CheckoutPage(driver)

        with allure.step("Авторизация в магазине"):
            login_page.open()
            login_page.login("standard_user", "secret_sauce")

        with allure.step("Добавление товаров в корзину"):
            products_page.add_product_to_cart("Sauce Labs Backpack")
            products_page.add_product_to_cart("Sauce Labs Bolt T-Shirt")
            products_page.add_product_to_cart("Sauce Labs Onesie")

        with allure.step("Переход в корзину и оформление заказа"):
            products_page.go_to_cart()
            cart_page.proceed_to_checkout()
            checkout_page.fill_checkout_info("John", "Doe", "12345")

        with allure.step("Проверка итоговой суммы"):
            total_text = checkout_page.get_total_amount()
            error_msg = f"Expected $58.29, but got {total_text}"
            assert "58.29" in total_text, error_msg
