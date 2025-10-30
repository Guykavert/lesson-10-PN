import allure
import pytest
from pages.calculator_page import CalculatorPage


@allure.feature("Калькулятор с задержкой")
@allure.severity(allure.severity_level.CRITICAL)
class TestCalculator:
    """Тесты для калькулятора с задержкой выполнения."""

    @allure.title("Вычисление 7+8 с задержкой 45 секунд")
    @allure.description("Тест проверяет работу калькулятора с установленной задержкой выполнения операций")
    def test_calculator_with_delay(self, driver):
        with allure.step("Инициализация страницы калькулятора"):
            calculator_page = CalculatorPage(driver)

        with allure.step("Открытие калькулятора и настройка задержки"):
            calculator_page.open()
            calculator_page.set_delay(45)

        with allure.step("Выполнение операции сложения 7 + 8"):
            calculator_page.click_button('7')
            calculator_page.click_button('+')
            calculator_page.click_button('8')
            calculator_page.click_button('=')

        with allure.step("Проверка результата вычисления"):
            result = calculator_page.get_result(timeout=50)
            expected = "15"
            with allure.step(f"Убедиться, что результат равен {expected}"):
                assert result == expected, f"Ожидался результат '{expected}', но получено '{result}'"
