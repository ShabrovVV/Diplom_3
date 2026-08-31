from selenium.webdriver.common.by import By


class LoginPageLocators:
    """Локаторы страницы авторизации."""

    TITLE = (By.XPATH, '//h2[text()="Вход"]')
    EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/parent::*/input")
    PASSWORD_INPUT = (By.XPATH, ".//input[@name='Пароль']")
    SUBMIT_BUTTON = (By.XPATH, '//button[text()="Войти"]')
