import allure
from pages.base_page import BasePage
from locators.feed_page_locators import FeedPageLocators

class FeedPage(BasePage):
    @allure.step("Получить количество выполненных заказов за всё время")
    def get_total_orders_count(self):
        return int(self.get_text(FeedPageLocators.TOTAL_ORDERS_COUNTER))

    @allure.step("Получить количество выполненных заказов за сегодня")
    def get_today_orders_count(self):
        return int(self.get_text(FeedPageLocators.TODAY_ORDERS_COUNTER))

    @allure.step("Получить список номеров заказов 'В работе'")
    def get_in_progress_orders(self):
        self.find_element_with_wait(FeedPageLocators.IN_PROGRESS_ORDERS_LIST)
        elements = self.driver.find_elements(*FeedPageLocators.IN_PROGRESS_ORDERS_LIST)
        return [element.text for element in elements]