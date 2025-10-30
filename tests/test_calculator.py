import allure
from pages.calculator_page import CalculatorPage


@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.CRITICAL)
class TestCalculator:
    @allure.title("Тест калькулятора с задержкой 45 секунд")
    @allure.description("Проверка вычисления 7+8 с задержкой 45 секунд")
    def test_calculator_with_delay(self, driver):
        with allure.step("Инициализация страницы калькулятора"):
            calculator_page = CalculatorPage(driver)

        with allure.step("Открытие калькулятора и настройка задержки"):
            calculator_page.open()
            calculator_page.set_delay(45)

        with allure.step("Выполнение вычисления 7 + 8"):
            calculator_page.click_button('7')
            calculator_page.click_button('+')
            calculator_page.click_button('8')
            calculator_page.click_button('=')

        with allure.step("Получение результата"):
            result = calculator_page.get_result(timeout=50)

        with allure.step("Проверка результата"):
            assert result == "15", f"Expected '15', but got '{result}'"
