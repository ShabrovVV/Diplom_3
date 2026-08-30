import allure

from data import URLs


@allure.epic("Stellar Burgers")
@allure.feature("Навигация")
class TestNavigation:

    @allure.title('Клик по "Конструктор" в шапке открывает страницу конструктора')
    def test_click_constructor_opens_constructor_page(self, main_page):
        main_page.open_order_feed()
        main_page.open_constructor()

        assert main_page.get_current_url() == URLs.BASE_URL
        assert main_page.is_constructor_page_opened()

    @allure.title('Клик по "Лента заказов" в шапке открывает страницу ленты заказов')
    def test_click_order_feed_opens_feed_page(self, main_page, order_feed_page):
        main_page.open_order_feed()

        assert main_page.get_current_url() == URLs.ORDER_FEED_URL
        assert order_feed_page.is_opened()
