import allure
from pages.main_page import MainPage
from pages.feed_page import FeedPage

@allure.suite("Раздел 'Лента заказов'")
class TestFeedPage:

    @allure.title("Увеличение счётчика 'Выполнено за всё время' при создании заказа")
    def test_create_order_increases_total_counter(self, driver):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)

        feed_page.open("feed")
        initial_total = feed_page.get_total_orders_count()

        main_page.open()
        main_page.create_order_and_get_number()

        feed_page.open("feed")
        new_total = feed_page.get_total_orders_count()

        assert new_total > initial_total

    @allure.title("Увеличение счётчика 'Выполнено за сегодня' при создании заказа")
    def test_create_order_increases_today_counter(self, driver):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)

        feed_page.open("feed")
        initial_today = feed_page.get_today_orders_count()

        main_page.open()
        main_page.create_order_and_get_number()

        feed_page.open("feed")
        new_today = feed_page.get_today_orders_count()

        assert new_today > initial_today

    @allure.title("Отображение номера заказа в разделе 'В работе'")
    def test_created_order_appears_in_progress_section(self, driver):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)

        main_page.open()
        order_number = main_page.create_order_and_get_number()

        feed_page.open("feed")
        in_progress_orders = feed_page.get_in_progress_orders()

        assert str(order_number) in in_progress_orders