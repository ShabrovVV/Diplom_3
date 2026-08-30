import allure

from pages.base_page import BasePage
from locators.order_feed_page_locators import OrderFeedPageLocators


class OrderFeedPage(BasePage):
    """Page Object страницы «Лента заказов»."""

    @allure.step("Проверить, что открыта страница ленты заказов")
    def is_opened(self):
        self.wait_for_visible(OrderFeedPageLocators.PAGE_TITLE)
        return self.is_visible(OrderFeedPageLocators.PAGE_TITLE)

    @allure.step('Получить значение счётчика "Выполнено за все время"')
    def get_total_completed_count(self):
        text = self.get_text(OrderFeedPageLocators.TOTAL_COMPLETED_COUNTER)
        return int(text.strip())

    @allure.step('Получить значение счётчика "Выполнено за сегодня"')
    def get_today_completed_count(self):
        text = self.get_text(OrderFeedPageLocators.TODAY_COMPLETED_COUNTER)
        return int(text.strip())

    @allure.step('Получить список номеров заказов из раздела "В работе"')
    def get_orders_in_progress(self):
        elements = self.find_all(OrderFeedPageLocators.ORDERS_IN_PROGRESS_LIST)
        return [el.text.strip() for el in elements]

    @allure.step('Проверить, что номер заказа {order_number} присутствует в разделе "В работе"')
    def is_order_in_progress(self, order_number):
        return order_number in self.get_orders_in_progress()

    @allure.step("Получить все номера заказов, показанные в тикере ленты (обе колонки)")
    def get_all_ticker_order_numbers(self):
        elements = self.find_all(OrderFeedPageLocators.ALL_TICKER_ORDER_NUMBERS)
        return [el.text.strip() for el in elements]

    @allure.step("Проверить, что номер заказа {order_number} отображается в тикере ленты")
    def is_order_in_ticker(self, order_number):
        return any(
    order_number in element.text
    for element in self.find_all(OrderFeedPageLocators.ALL_TICKER_ORDER_NUMBERS)
)
