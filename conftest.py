import pytest
import allure
from helpers.api_helpers import create_user, delete_user
from selenium import webdriver
from data import URLs
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.order_feed_page import OrderFeedPage


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome,firefox",
        help=(
            "Браузер(ы) для запуска тестов через запятую: "
            "chrome, firefox (по умолчанию — оба, "
            "каждый тест выполняется сначала в Chrome, затем в Firefox)"
        ),
    )


def pytest_generate_tests(metafunc):
    if "driver" in metafunc.fixturenames:
        browsers = [b.strip() for b in metafunc.config.getoption("--browser").split(",") if b.strip()]
        metafunc.parametrize("driver", browsers, indirect=True, ids=browsers)


@pytest.fixture
def driver(request):
    browser_name = request.param

    if browser_name == "chrome":
        options = ChromeOptions()
        web_driver = webdriver.Chrome(options=options)
    elif browser_name == "firefox":
        options = FirefoxOptions()
        web_driver = webdriver.Firefox(options=options)
    else:
        raise ValueError(f"Неподдерживаемый браузер: {browser_name}")

    
    web_driver.maximize_window()

    web_driver.get(URLs.BASE_URL)
    yield web_driver
    web_driver.quit()


@pytest.fixture
def main_page(driver):
    return MainPage(driver)


@pytest.fixture
def order_feed_page(driver):
    return OrderFeedPage(driver)


@pytest.fixture
def user():
    """
    Создаёт уникального тестового пользователя через API.
    После завершения теста пользователь удаляется.
    """

    with allure.step("Создать тестового пользователя через API"):
        user_data, access_token = create_user()

    yield user_data

    with allure.step("Удалить тестового пользователя через API"):
        delete_user(access_token)


@pytest.fixture
def authorized_main_page(driver, main_page, user):
    """
    Возвращает MainPage для авторизованного тестового пользователя.
    Пользователь создаётся и удаляется через API.
    """

    main_page.open_login_page()

    login_page = LoginPage(driver)
    login_page.login(
        user["email"],
        user["password"],
    )

    main_page.open_constructor()

    return main_page
