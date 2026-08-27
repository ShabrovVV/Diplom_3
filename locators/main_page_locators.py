from selenium.webdriver.common.by import By

class MainPageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[contains(text(),'Конструктор')]")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[contains(text(),'Лента Заказов')]")
    INGREDIENT_CARD = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient_ingredient')])[1]")
    INGREDIENT_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]")
    INGREDIENT_MODAL_CLOSE_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//button[contains(@class, 'close')]")
    INGREDIENT_COUNTER = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient_ingredient')])[1]//p[contains(@class, 'counter')]")
    BASKET_AREA = (By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]")
    CREATE_ORDER_BUTTON = (By.XPATH, "//button[contains(text(),'Оформить заказ')]")
    MODAL_ORDER_NUMBER = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title')]")
    MODAL_ORDER_CLOSE_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//button[contains(@class, 'close')]")