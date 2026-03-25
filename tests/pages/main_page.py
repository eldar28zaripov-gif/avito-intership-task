from utils.base_page import BasePage
from utils.locators import MainPageLocators, CommonLocators


class MainPage(BasePage):
    """Page Object для главной страницы"""

    def open_main_page(self):
        """Открыть главную страницу"""
        self.go_to_site("/")

    def set_price_range(self, min_price, max_price):
        """Установить диапазон цен"""
        self.input_text(MainPageLocators.PRICE_MIN_INPUT, str(min_price))
        self.input_text(MainPageLocators.PRICE_MAX_INPUT, str(max_price))

    def get_all_prices(self):
        """Получить все цены на странице"""
        prices_text = self.get_all_texts(MainPageLocators.ITEM_PRICE)
        prices = []
        for price_str in prices_text:
            # Извлечь число из строки "12 345 ₽"
            try:
                price = int(price_str.replace(" ", "").replace("₽", "").strip())
                prices.append(price)
            except:
                pass
        return prices

    def apply_filter(self):
        """Применить фильтр"""
        if self.is_element_visible(MainPageLocators.APPLY_FILTER_BUTTON):
            self.click_element(MainPageLocators.APPLY_FILTER_BUTTON)

    def select_sort_order(self, sort_by="По цене", order="возрастание"):
        """Выбрать сортировку"""
        try:
            self.click_element(MainPageLocators.SORT_SELECT)
            self.driver.find_element(*MainPageLocators.SORT_SELECT).send_keys(sort_by)
        except:
            pass

    def select_category(self, category_name):
        """Выбрать категорию"""
        try:
            select_element = self.find_clickable_element(MainPageLocators.CATEGORY_SELECT)
            self.driver.execute_script("arguments[0].click();", select_element)
        except:
            pass

    def toggle_urgent_filter(self):
        """Включить фильтр 'Только срочные'"""
        if self.is_element_visible(MainPageLocators.URGENT_TOGGLE):
            self.click_element(MainPageLocators.URGENT_TOGGLE)

    def get_items_count(self):
        """Получить количество объявлений на странице"""
        items = self.find_all_elements(MainPageLocators.ITEMS_LIST)
        return len([item for item in items if item.is_displayed()])

    def has_urgent_badge(self):
        """Проверить наличие срочного объявления"""
        urgent_items = self.find_all_elements(MainPageLocators.ITEM_URGENT_BADGE)
        return len(urgent_items) > 0

    def reset_filters(self):
        """Сбросить все фильтры"""
        if self.is_element_visible(MainPageLocators.RESET_BUTTON):
            self.click_element(MainPageLocators.RESET_BUTTON)

    def search(self, query):
        """Поиск по названию"""
        if self.is_element_visible(MainPageLocators.SEARCH_INPUT):
            self.input_text(MainPageLocators.SEARCH_INPUT, query)
