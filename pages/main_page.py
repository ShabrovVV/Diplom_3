import allure
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from locators.order_feed_page_locators import OrderFeedPageLocators


class MainPage(BasePage):
    """Page Object главной страницы (конструктор бургера)."""

    # --- Навигация ---

    @allure.step('Перейти в раздел "Конструктор"')
    def open_constructor(self):
        self.click_and_wait(
            MainPageLocators.CONSTRUCTOR_LINK,
            EC.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_TITLE),
        )

    @allure.step('Перейти в раздел "Лента заказов"')
    def open_order_feed(self):
        self.click_and_wait(
            MainPageLocators.ORDER_FEED_LINK,
            EC.visibility_of_element_located(OrderFeedPageLocators.PAGE_TITLE),
        )

    @allure.step('Открыть страницу авторизации по кнопке "Войти в аккаунт"')
    def open_login_page(self):
        self.click_and_wait(
            MainPageLocators.LOGIN_BUTTON_HEADER,
            EC.url_contains("login"),
        )

    @allure.step("Проверить, что открыта страница конструктора")
    def is_constructor_page_opened(self):
        return self.is_visible(MainPageLocators.CONSTRUCTOR_TITLE)

    # --- Ингредиенты ---

    @allure.step("Кликнуть по ингредиенту (булке)")
    def click_bun_ingredient(self):
        self.click(MainPageLocators.BUN_INGREDIENT)

    @allure.step("Проверить, что открылось окно с деталями ингредиента")
    def is_ingredient_details_modal_opened(self):
        self.wait_for_visible(MainPageLocators.INGREDIENT_DETAILS_TITLE)
        return self.is_visible(MainPageLocators.INGREDIENT_DETAILS_TITLE)

    @allure.step("Закрыть модальное окно по крестику")
    def close_modal(self):
        self.click(MainPageLocators.MODAL_CLOSE_BUTTON)

    @allure.step("Проверить, что окно с деталями ингредиента закрыто")
    def is_ingredient_details_modal_closed(self):
        self.wait_for_invisible(MainPageLocators.INGREDIENT_DETAILS_TITLE)
        return not self.is_visible(MainPageLocators.INGREDIENT_DETAILS_TITLE)

    @allure.step("Получить текущее значение счётчика булки")
    def get_bun_counter_value(self):
        try:
            counter = self.find_element(
                MainPageLocators.INGREDIENT_COUNTER
            )
            return int(counter.text.strip())
        except Exception:
            return 0

    @allure.step("Добавить булку в заказ перетаскиванием")
    def add_bun_to_order(self):
        self.drag_ingredient_to_basket(
            MainPageLocators.BUN_INGREDIENT,
            MainPageLocators.ORDER_BASKET_DROP_ZONE,
        )
        self.wait_for_visible(MainPageLocators.INGREDIENT_COUNTER)

    # --- Оформление заказа ---

    @allure.step('Нажать кнопку "Оформить заказ"')
    def click_create_order(self):
        self.click(MainPageLocators.CREATE_ORDER_BUTTON)
        self.wait_for_visible(MainPageLocators.ORDER_ID_LABEL)

    @allure.step("Получить номер оформленного заказа")
    def get_order_number(self):
        # Номер заказа подгружается асинхронно, сначала показывается заглушка "9999"
        self.wait.until(lambda d: self.get_text(MainPageLocators.ORDER_NUMBER) != "9999")
        return self.get_text(MainPageLocators.ORDER_NUMBER)

    @allure.step("Закрыть модальное окно с номером заказа")
    def close_order_modal(self):
        self.click(MainPageLocators.MODAL_CLOSE_BUTTON)
        self.wait_for_invisible(MainPageLocators.ORDER_ID_LABEL)

    @allure.step("Оформить заказ из одной булки и получить его номер")
    def create_simple_order(self):
        """Готовый сценарий: добавить булку, оформить заказ, закрыть окно, вернуть номер."""
        self.add_bun_to_order()
        self.click_create_order()
        order_number = self.get_order_number()
        self.close_order_modal()
        return order_number
