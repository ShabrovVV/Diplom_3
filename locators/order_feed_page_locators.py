from selenium.webdriver.common.by import By


class OrderFeedPageLocators:
    """Локаторы страницы «Лента заказов»."""

    PAGE_TITLE = (By.XPATH, '//h1[text()="Лента заказов"]')

    # Счётчики в правой колонке ленты
    TOTAL_COMPLETED_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_COMPLETED_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")

    
    ORDERS_IN_PROGRESS_LIST = (
        By.XPATH,
        "//ul[contains(@class, 'OrderFeed_orderListReady__')]//li[contains(@class, 'text_type_digits-default')]",
    )

    
    ALL_TICKER_ORDER_NUMBERS = (
        By.XPATH,
        "//ul[contains(@class, 'OrderFeed_orderList')]//li",
    )
