import allure
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators
from locators.main_page_locators import MainPageLocators


class LoginPage(BasePage):
    """Page Object страницы авторизации."""

    @allure.step("Авторизоваться под пользователем {email}")
    def login(self, email, password):
        self.wait_for_visible(LoginPageLocators.TITLE)
        self.type_text(LoginPageLocators.EMAIL_INPUT, email)
        self.type_text(LoginPageLocators.PASSWORD_INPUT, password)
        # После успешного входа в шапке появляется ссылка "Личный кабинет"
        self.click_and_wait(
            LoginPageLocators.SUBMIT_BUTTON,
            EC.visibility_of_element_located(MainPageLocators.PROFILE_LINK),
        )
