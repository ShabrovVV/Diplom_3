import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException

from data import Timeouts


class BasePage:
    """Базовый класс для всех Page Object'ов приложения."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Timeouts.DEFAULT)

    @allure.step("Открыть страницу {url}")
    def open(self, url):
        self.driver.get(url)

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Кликнуть по элементу {locator} и дождаться результата (с повторной попыткой при необходимости)")
    def click_and_wait(self, locator, wait_condition, attempts=3, attempt_timeout=5):
        last_exception = None
        for _ in range(attempts):
            self.click(locator)
            try:
                WebDriverWait(self.driver, attempt_timeout).until(wait_condition)
                return
            except TimeoutException as exc:
                last_exception = exc
        raise last_exception

    @allure.step("Дождаться кликабельности и кликнуть по элементу {locator}")
    def click(self, locator):
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
        except (ElementClickInterceptedException, TimeoutException):
            element = self.driver.find_element(*locator)
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Ввести текст в поле {locator}")
    def type_text(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    @allure.step("Получить текст элемента {locator}")
    def get_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    @allure.step("Найти элемент {locator}")
    def find_element(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Дождаться появления элемента {locator}")
    def wait_for_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Дождаться исчезновения элемента {locator}")
    def wait_for_invisible(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    @allure.step("Проверить, что элемент {locator} отображается")
    def is_visible(self, locator):
        try:
            return self.driver.find_element(*locator).is_displayed()
        except Exception:
            return False

    @allure.step("Найти все элементы {locator}")
    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step("Перетащить элемент {source} на {target} (ActionChains)")
    def drag_and_drop(self, source, target):
        source_el = self.wait.until(EC.presence_of_element_located(source))
        target_el = self.wait.until(EC.presence_of_element_located(target))
        ActionChains(self.driver).drag_and_drop(source_el, target_el).perform()

    @allure.step("Перетащить элемент {source} на {target} через JavaScript (для Firefox)")
    def drag_and_drop_js(self, source, target):
        source_el = self.wait.until(EC.presence_of_element_located(source))
        target_el = self.wait.until(EC.presence_of_element_located(target))
        script = """
            function fireEvent(element, type, dataTransfer) {
                var event = new Event(type, {bubbles: true, cancelable: true});
                event.dataTransfer = dataTransfer;
                element.dispatchEvent(event);
            }
            var dataTransfer = new DataTransfer();
            fireEvent(arguments[0], 'dragstart', dataTransfer);
            fireEvent(arguments[1], 'dragenter', dataTransfer);
            fireEvent(arguments[1], 'dragover', dataTransfer);
            fireEvent(arguments[1], 'drop', dataTransfer);
            fireEvent(arguments[0], 'dragend', dataTransfer);
        """
        self.driver.execute_script(script, source_el, target_el)

    @allure.step("Определить имя текущего браузера")
    def browser_name(self):
        return self.driver.capabilities.get("browserName", "").lower()

    @allure.step("Перетащить ингредиент в корзину (кроссбраузерно)")
    def drag_ingredient_to_basket(self, source, target):
        """
        В Firefox стандартный ActionChains drag_and_drop не всегда
        триггерит обработчики react-dnd, поэтому используем JS-эмуляцию.
        """
        if self.browser_name() == "firefox":
            self.drag_and_drop_js(source, target)
        else:
            self.drag_and_drop(source, target)
