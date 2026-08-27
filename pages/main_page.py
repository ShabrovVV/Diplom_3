import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators

class MainPage(BasePage):
    @allure.step("Нажать на кнопку 'Конструктор'")
    def click_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Нажать на кнопку 'Лента Заказов'")
    def click_order_feed(self):
        self.click(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Кликнуть на ингредиент")
    def click_ingredient(self):
        self.click(MainPageLocators.INGREDIENT_CARD)

    @allure.step("Закрыть модальное окно детали ингредиента")
    def close_ingredient_modal(self):
        self.click(MainPageLocators.INGREDIENT_MODAL_CLOSE_BUTTON)

    @allure.step("Проверить видимость модального окна детали ингредиента")
    def is_ingredient_modal_displayed(self):
        return self.is_element_displayed(MainPageLocators.INGREDIENT_MODAL)

    @allure.step("Проверить закрытие модального окна детали ингредиента")
    def is_ingredient_modal_closed(self):
        return self.is_element_invisible(MainPageLocators.INGREDIENT_MODAL)

    @allure.step("Добавить ингредиент в заказ")
    def add_ingredient_to_order(self):
        self.drag_and_drop(MainPageLocators.INGREDIENT_CARD, MainPageLocators.BASKET_AREA)

    @allure.step("Получить счетчик ингредиента")
    def get_ingredient_counter_value(self):
        return int(self.get_text(MainPageLocators.INGREDIENT_COUNTER))

    @allure.step("Оформить заказ и получить его номер")
    def create_order_and_get_number(self):
        self.add_ingredient_to_order()
        self.click(MainPageLocators.CREATE_ORDER_BUTTON)
        order_number = self.get_text(MainPageLocators.MODAL_ORDER_NUMBER)
        self.click(MainPageLocators.MODAL_ORDER_CLOSE_BUTTON)
        return order_number