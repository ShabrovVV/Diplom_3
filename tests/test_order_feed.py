import allure


@allure.epic("Stellar Burgers")
@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title('При создании заказа счётчик "Выполнено за все время" увеличивается')
    def test_total_completed_counter_increases(self, authorized_main_page, order_feed_page):
        authorized_main_page.open_order_feed()
        count_before = order_feed_page.get_total_completed_count()

        authorized_main_page.open_constructor()
        authorized_main_page.create_simple_order()
        authorized_main_page.open_order_feed()

        order_feed_page.wait.until(
            lambda d: order_feed_page.get_total_completed_count() > count_before
        )
        assert order_feed_page.get_total_completed_count() > count_before

    @allure.title('При создании заказа счётчик "Выполнено за сегодня" увеличивается')
    def test_today_completed_counter_increases(self, authorized_main_page, order_feed_page):
        authorized_main_page.open_order_feed()
        count_before = order_feed_page.get_today_completed_count()

        authorized_main_page.open_constructor()
        authorized_main_page.create_simple_order()
        authorized_main_page.open_order_feed()

        order_feed_page.wait.until(
            lambda d: order_feed_page.get_today_completed_count() > count_before
        )
        assert order_feed_page.get_today_completed_count() > count_before

    @allure.title('После оформления заказа его номер появляется в тикере ленты заказов')
    def test_new_order_appears_in_progress_section(self, authorized_main_page, order_feed_page):
        order_number = authorized_main_page.create_simple_order()

        authorized_main_page.open_order_feed()
        order_feed_page.wait.until(
            lambda d: order_feed_page.is_order_in_ticker(order_number)
        )

        assert order_feed_page.is_order_in_ticker(order_number)
