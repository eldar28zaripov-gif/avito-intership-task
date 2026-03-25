from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time


class BasePage:
    """
    Базовый класс для всех страниц.
    Содержит общие методы для работы с элементами.
    """

    def __init__(self, driver):
        self.driver = driver
        self.base_url = "https://cerulean-praline-8e5aa6.netlify.app"
        self.wait = WebDriverWait(driver, 10)

    def go_to_site(self, path="/"):
        """Перейти на сайт"""
        self.driver.get(self.base_url + path)
        # Ждать загрузки страницы (для SPA приложений)
        WebDriverWait(self.driver, 30).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )
        # Дополнительное ожидание для React
        time.sleep(3)  # Можно уменьшить, если сайт быстрый

    def find_element(self, locator, timeout=10):
        """Найти элемент с ожиданием его присутствия"""
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def find_clickable_element(self, locator, timeout=15):
        """Найти кликабельный элемент с ожиданием"""
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def find_all_elements(self, locator):
        """Найти все элементы по локатору"""
        return self.driver.find_elements(*locator)

    def click_element(self, locator):
        """Клик по элементу"""
        element = self.find_clickable_element(locator)
        element.click()

    def input_text(self, locator, text):
        """Ввести текст в поле"""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_element_text(self, locator):
        """Получить текст элемента"""
        element = self.find_element(locator)
        return element.text

    def get_all_texts(self, locator):
        """Получить список текстов всех элементов"""
        elements = self.find_all_elements(locator)
        return [el.text for el in elements]

    def is_element_visible(self, locator, timeout=10):
        """Проверить видимость элемента"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except:
            return False

    def scroll_to_element(self, locator):
        """Скроллить到到 элементу"""
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        time.sleep(0.5)

    def wait_for_url_change(self, timeout=10):
        """Ждать изменения URL"""
        old_url = self.driver.current_url
        wait = WebDriverWait(self.driver, timeout)
        wait.until(lambda driver: driver.current_url != old_url)

    def get_items_count(self):
        """Получить количество элементов на странице (базовая реализация)"""
        # Это заглушка, в MainPage может быть переопределена
        items = self.find_all_elements((By.CSS_SELECTOR, '[class*="item"], .item, [class*="card"], .card'))
        return len([item for item in items if item.is_displayed()])

    def get_current_url(self):
        """Получить текущий URL"""
        return self.driver.current_url

    def select_option_by_value(self, locator, value):
        """Выбрать опцию в select по значению value атрибута"""
        from selenium.webdriver.support.select import Select
        element = self.find_element(locator)
        select = Select(element)
        select.select_by_value(value)
        time.sleep(1)  # Ждать применения выбора

    def select_option_by_text(self, locator, text):
        """Выбрать опцию в select по видимому тексту"""
        from selenium.webdriver.support.select import Select
        element = self.find_element(locator)
        select = Select(element)
        select.select_by_visible_text(text)
        time.sleep(1)  # Ждать применения выбора

    def get_selected_option_text(self, locator):
        """Получить текст выбранной опции в select"""
        from selenium.webdriver.support.select import Select
        element = self.find_element(locator)
        select = Select(element)
        return select.first_selected_option.text

    def is_checkbox_checked(self, locator):
        """Проверить, отмечен ли чекбокс"""
        element = self.find_element(locator)
        is_checked = element.is_selected()
        return is_checked

    def toggle_checkbox(self, locator):
        """Переключить чекбокс (если не отмечен - отметить, если отмечен - убрать)"""
        element = self.find_clickable_element(locator)
        is_checked = element.is_selected()
        if not is_checked:
            element.click()
            time.sleep(1)
        return True

