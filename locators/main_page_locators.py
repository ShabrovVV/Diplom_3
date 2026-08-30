from selenium.webdriver.common.by import By


class MainPageLocators:
    """Локаторы главной страницы (конструктор бургера)."""

    # --- Навигация в шапке ---
    CONSTRUCTOR_LINK = (By.XPATH, '//p[text()="Конструктор"]/parent::a')
    ORDER_FEED_LINK = (By.XPATH, '//p[text()="Лента Заказов"]/parent::a')
    LOGIN_BUTTON_HEADER = (By.XPATH, '//button[text()="Войти в аккаунт"]')
    PROFILE_LINK = (By.XPATH, '//p[text()="Личный Кабинет"]')

    # --- Признак того, что мы на странице конструктора ---
    CONSTRUCTOR_TITLE = (By.XPATH, '//h1[text()="Соберите бургер"]')

    # --- Ингредиенты ---
    BUN_INGREDIENT = (By.XPATH, '//p[text()="Флюоресцентная булка R2-D3"]/ancestor::a')
    INGREDIENT_COUNTER = (By.XPATH, "//*[contains(@class, 'counter_counter__num__')]")

    # --- Всплывающее окно с деталями ингредиента ---
    INGREDIENT_DETAILS_TITLE = (By.XPATH, '//h2[text()="Детали ингредиента"]')
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
    
    # --- Корзина / оформление заказа ---
    ORDER_BASKET_DROP_ZONE = (By.XPATH, "//div[contains(@class, 'BurgerConstructor_basket__container__')]")
    CREATE_ORDER_BUTTON = (By.XPATH, '//button[text()="Оформить заказ"]')

    # --- Модальное окно с номером заказа ---
    ORDER_NUMBER = (By.XPATH, "//*[contains(@class, 'Modal_modal__title_shadow__')]")
    ORDER_ID_LABEL = (By.XPATH, '//p[text()="идентификатор заказа"]')
    