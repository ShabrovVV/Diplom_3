class URLs:
    """Адреса страниц и API Stellar Burgers."""

    BASE_URL = "https://stellarburgers.education-services.ru/"
    ORDER_FEED_URL = BASE_URL + "feed"
    LOGIN_URL = BASE_URL + "login"

    CREATE_USER_API = (
        "https://stellarburgers.education-services.ru/api/auth/register"
    )
    DELETE_USER_API = (
        "https://stellarburgers.education-services.ru/api/auth/user"
    )


class Timeouts:
    """Тайм-ауты ожидания элементов."""

    DEFAULT = 15


class UserData:
    """Данные для создания тестового пользователя."""

    PASSWORD = "password123"
    NAME = "Автотест"


class Ingredients:
    """Названия ингредиентов, участвующих в тестах."""

    BUN = "Флюоресцентная булка R2-D3"
    SAUCE = "Соус фирменный Space Sauce"