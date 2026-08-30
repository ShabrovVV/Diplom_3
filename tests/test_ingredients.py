import allure


@allure.epic("Stellar Burgers")
@allure.feature("Ингредиенты")
class TestIngredients:

    @allure.title("Клик по ингредиенту открывает окно с деталями")
    def test_ingredient_click_opens_details_modal(self, main_page):
        main_page.click_bun_ingredient()

        assert main_page.is_ingredient_details_modal_opened()

    @allure.title("Окно с деталями ингредиента закрывается по клику на крестик")
    def test_ingredient_modal_closes_by_cross_button(self, main_page):
        main_page.click_bun_ingredient()
        assert main_page.is_ingredient_details_modal_opened()

        main_page.close_modal()

        assert main_page.is_ingredient_details_modal_closed()

    @allure.title("При добавлении ингредиента в заказ счётчик увеличивается")
    def test_counter_increases_after_adding_ingredient(self, main_page):
        counter_before = main_page.get_bun_counter_value()

        main_page.add_bun_to_order()
        counter_after = main_page.get_bun_counter_value()

        assert counter_after > counter_before
