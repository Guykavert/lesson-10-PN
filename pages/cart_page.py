from selenium.webdriver.common.by import By
import allure


class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.checkout_button = (By.ID, "checkout")

    @allure.step("Начать оформление заказа")
    def proceed_to_checkout(self):
        self.driver.find_element(*self.checkout_button).click()
