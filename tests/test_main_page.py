import allure
from pages.main_page import MainPage

@allure.suite("Главная страница — Основной функционал")
class TestMainPage:

    @allure.title("Переход по клику на 'Конструктор'")
    def test_click_constructor_navigates_to_main_page(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_order_feed()
        main_page.click_constructor()
        assert driver.current_url == f"{main_page.base_url}"

    @allure.title("Переход по клику на 'Лента заказов'")
    def test_click_order_feed_navigates_to_feed_page(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_order_feed()
        assert "feed" in driver.current_url

    @allure.title("Появление модального окна при клике на ингредиент")
    def test_click_ingredient_opens_modal(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_ingredient()
        assert main_page.is_ingredient_modal_displayed()

    @allure.title("Закрытие модального окна кликом по крестику")
    def test_close_ingredient_modal_by_cross_button(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_ingredient()
        main_page.close_ingredient_modal()
        assert main_page.is_ingredient_modal_closed()

    @allure.title("Увеличение счётчика ингредиента при добавлении в заказ")
    def test_add_ingredient_increases_counter(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.add_ingredient_to_order()
        new_count = main_page.get_ingredient_counter_value()
        assert new_count > 0