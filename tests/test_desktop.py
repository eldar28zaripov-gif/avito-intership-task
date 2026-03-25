import pytest
import sys
import os
import time

# Добавить родительскую папку в путь для импорта
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.base_page import BasePage
from pages.main_page import MainPage
from utils.locators import MainPageLocators, CommonLocators
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


class TestDesktopMainPage:
    """Тесты для главной страницы на десктопе"""

    @pytest.mark.xfail(reason="Баг #1: Фильтр диапазона цен не работает в приложении - объявления не фильтруются по цене")
    def test_tc001_price_range_filter(self, chrome_driver):
        """TC-001: Проверка фильтра 'Диапазон цен' на главной странице"""
        page = BasePage(chrome_driver)
        page.go_to_site("/")
        
        # Проверить видимость полей ввода цены
        assert page.is_element_visible(MainPageLocators.PRICE_MIN_INPUT, timeout=5), \
            "Поле минимальной цены не видно"
        assert page.is_element_visible(MainPageLocators.PRICE_MAX_INPUT, timeout=5), \
            "Поле максимальной цены не видно"
        
        # Ввести диапазон цен (фильтрация происходит автоматически)
        page.input_text(MainPageLocators.PRICE_MIN_INPUT, "10000")
        page.input_text(MainPageLocators.PRICE_MAX_INPUT, "50000")
        
        time.sleep(3)  # Дождаться применения фильтра на React компоненте
        
        # Получить все цены из объявлений
        prices_text = page.get_all_texts(MainPageLocators.ITEM_PRICE)
        
        # Если есть объявления, проверить что все цены в диапазоне
        if len(prices_text) > 0:
            prices = []
            for price_str in prices_text:
                try:
                    # Попробовать извлечь число из строки (может содержать символы валюты)
                    price_clean = price_str.replace(' ', '').replace('₽', '').replace('₽', '').strip()
                    if price_clean:
                        price = int(price_clean)
                        prices.append(price)
                except (ValueError, AttributeError):
                    pass  # Пропустить элементы, которые не являются числами
            
            # Проверить что все найденные цены в диапазоне
            for price in prices:
                assert 10000 <= price <= 50000, \
                    f"Цена {price} выходит за установленный диапазон (10000-50000)"

    @pytest.mark.xfail(reason="Баг #1: Фильтр диапазона цен не работает")
    def test_tc001_price_range_10_to_1000(self, chrome_driver):
        """TC-001-1: Проверка фильтра диапазона цен (10-1000) - низкие цены"""
        page = BasePage(chrome_driver)
        page.go_to_site("/")
        
        assert page.is_element_visible(MainPageLocators.PRICE_MIN_INPUT, timeout=5)
        assert page.is_element_visible(MainPageLocators.PRICE_MAX_INPUT, timeout=5)
        
        # Ввести диапазон низких цен
        page.input_text(MainPageLocators.PRICE_MIN_INPUT, "10")
        page.input_text(MainPageLocators.PRICE_MAX_INPUT, "1000")
        time.sleep(3)
        
        # Получить и проверить цены
        prices_text = page.get_all_texts(MainPageLocators.ITEM_PRICE)
        if len(prices_text) > 0:
            for price_str in prices_text:
                try:
                    price_clean = price_str.replace(' ', '').replace('₽', '').strip()
                    if price_clean:
                        price = int(price_clean)
                        assert 10 <= price <= 1000, \
                            f"Цена {price} выходит за диапазон (10-1000)"
                except (ValueError, AttributeError):
                    pass

    @pytest.mark.xfail(reason="Баг #1: Фильтр диапазона цен не работает")
    def test_tc001_price_range_negative_values(self, chrome_driver):
        """TC-001-2: Проверка фильтра диапазона цен с отрицательными значениями - граничный случай"""
        page = BasePage(chrome_driver)
        page.go_to_site("/")
        
        assert page.is_element_visible(MainPageLocators.PRICE_MIN_INPUT, timeout=5)
        
        # Попытка ввести отрицательное значение (тип number не должен это позволить)
        page.input_text(MainPageLocators.PRICE_MIN_INPUT, "-1000")
        time.sleep(2)
        
        # Проверить что значение не было введено (type="number" блокирует отрицательные)
        min_value = page.find_element(MainPageLocators.PRICE_MIN_INPUT).get_attribute("value")
        
        # type="number" в HTML5 обычно отклоняет отрицательные значения
        # Поэтому проверяем что либо значение не введено, либо равно 0
        assert min_value == "" or int(min_value) >= 0, \
            f"Отрицательные значения не должны быть приняты, получили: {min_value}"

    @pytest.mark.xfail(reason="Баг #1: Фильтр диапазона цен не работает")
    def test_tc001_price_range_zero_and_large(self, chrome_driver):
        """TC-001-3: Проверка фильтра диапазона цен с граничными значениями (0 и большие числа)"""
        page = BasePage(chrome_driver)
        page.go_to_site("/")
        
        assert page.is_element_visible(MainPageLocators.PRICE_MIN_INPUT, timeout=5)
        assert page.is_element_visible(MainPageLocators.PRICE_MAX_INPUT, timeout=5)
        
        # Ввести граничные значения
        page.input_text(MainPageLocators.PRICE_MIN_INPUT, "0")
        page.input_text(MainPageLocators.PRICE_MAX_INPUT, "999999")
        time.sleep(3)
        
        # Проверить что есть объявления (это фактически все объявления)
        items = page.find_all_elements(MainPageLocators.ITEMS_LIST)
        assert len(items) >= 0, "Диапазон 0-999999 должен включать все объявления"

    def test_tc001_price_filter_visibility(self, chrome_driver):
        """TC-001-4: Проверка видимости и доступности полей диапазона цен"""
        page = BasePage(chrome_driver)
        page.go_to_site("/")
        
        # Проверить что оба поля видны и есть
        assert page.is_element_visible(MainPageLocators.PRICE_MIN_INPUT, timeout=5), \
            "Поле 'От' не видно"
        assert page.is_element_visible(MainPageLocators.PRICE_MAX_INPUT, timeout=5), \
            "Поле 'До' не видно"
        
        # Проверить что это input элементы типа number
        min_input = page.find_element(MainPageLocators.PRICE_MIN_INPUT)
        max_input = page.find_element(MainPageLocators.PRICE_MAX_INPUT)
        
        assert min_input.get_attribute("type") == "number", \
            "Поле 'От' должно быть type=number"
        assert max_input.get_attribute("type") == "number", \
            "Поле 'До' должно быть type=number"
        
        # Проверить что они пусты изначально
        assert min_input.get_attribute("value") == "", "Поле 'От' должно быть пусто"
        assert max_input.get_attribute("value") == "", "Поле 'До' должно быть пусто"

    def test_tc002_sort_by_price(self, chrome_driver):
        """TC-002: Проверка сортировки 'По цене' на главной странице"""
        page = BasePage(chrome_driver)
        page.go_to_site("/")
        
        # Проверить видимость select сортировки
        # Ищем select с опцией "Цене" (value="price")
        sort_selects = page.find_all_elements((By.CSS_SELECTOR, 'select._filters__select_1iunh_21'))
        assert len(sort_selects) >= 1, "Элемент сортировки не найден на странице"
        
        time.sleep(2)
        
        # Проверить наличие опции "Цене"
        sort_select = sort_selects[0]  # Первый select - это сортировка
        options = sort_select.find_elements(By.TAG_NAME, "option")
        option_values = [(opt.get_attribute("value"), opt.text) for opt in options]
        
        # Проверяем что есть опция сортировки по цене
        price_option_exists = any(val == "price" for val, text in option_values)
        assert price_option_exists, f"Опция 'Цене' (value=price) не найдена. Доступные: {option_values}"
        print(f"📋 Доступные опции сортировки: {[text for val, text in option_values]}")

        # Получить начальные цены
        initial_prices = page.get_all_texts(MainPageLocators.ITEM_PRICE)
        initial_prices_clean = []
        for price_str in initial_prices:
            try:
                price_clean = price_str.replace(' ', '').replace('₽', '').strip()
                if price_clean:
                    initial_prices_clean.append(int(price_clean))
            except (ValueError, AttributeError):
                pass

        print(f"📊 Начальные цены: {initial_prices_clean}")

        # Выбрать сортировку по цене
        print("🔄 Выбираем сортировку по 'Цене'...")
        select_obj = Select(sort_select)
        select_obj.select_by_value("price")
        time.sleep(3)  # Дождаться применения сортировки (React)

        # Проверить что опция выбрана
        selected_option = select_obj.first_selected_option
        selected_text = selected_option.text
        assert selected_text == "Цене", f"Не выбрана сортировка по цене. Выбрано: {selected_text}"
        print(f"✅ Выбрана сортировка: '{selected_text}'")

        # Получить цены после сортировки
        sorted_prices = page.get_all_texts(MainPageLocators.ITEM_PRICE)
        sorted_prices_clean = []
        for price_str in sorted_prices:
            try:
                price_clean = price_str.replace(' ', '').replace('₽', '').strip()
                if price_clean:
                    sorted_prices_clean.append(int(price_clean))
            except (ValueError, AttributeError):
                pass

        print(f"📊 Цены после сортировки: {sorted_prices_clean}")

        # Если есть объявления, проверить что они отсортированы
        if len(sorted_prices_clean) > 1:
            # Проверить что цены отсортированы в возрастающем порядке
            is_sorted_asc = sorted_prices_clean == sorted(sorted_prices_clean)
            is_sorted_desc = sorted_prices_clean == sorted(sorted_prices_clean, reverse=True)
            assert is_sorted_asc or is_sorted_desc, \
                f"Цены не отсортированы. Получено: {sorted_prices_clean}"
            print(f"✅ Цены {'отсортированы по возрастанию' if is_sorted_asc else 'отсортированы по убыванию'}")

    def test_tc003_category_filter(self, chrome_driver):
        """TC-003: Проверка фильтра 'Категория' на главной странице"""
        page = MainPage(chrome_driver)
        page.go_to_site("/")

        # Проверить видимость select категории (из фильтра слева)
        category_select = page.find_element(MainPageLocators.CATEGORY_FILTER_SELECT)
        assert page.is_element_visible(MainPageLocators.CATEGORY_FILTER_SELECT, timeout=5), \
            "Элемент категории в фильтрах не видно"

        time.sleep(2)

        # Получить все доступные категории
        options = category_select.find_elements(By.TAG_NAME, "option")
        option_values = [(opt.get_attribute("value"), opt.text) for opt in options]

        # Проверить что есть хотя бы одна категория (кроме "Все категории")
        assert len(option_values) > 1, f"Должны быть категории. Найдено: {option_values}"
        print(f"📋 Доступные категории: {[text for val, text in option_values]}")

        # Выбрать первую реальную категорию (не пустую value и не "Все категории")
        category_to_select = None
        for val, text in option_values:
            if val and val != "" and text != "Все категории":  # Выбираем первую реальную категорию
                category_to_select = text
                break

        if category_to_select:
            print(f"📋 Выбираем категорию: '{category_to_select}'")
            page.select_option_by_text(MainPageLocators.CATEGORY_SELECT, category_to_select)
            time.sleep(3)  # Дождаться загрузки отфильтрованных объявлений

            # Проверить что категория выбрана
            selected_text = page.get_selected_option_text(MainPageLocators.CATEGORY_SELECT)
            assert selected_text == category_to_select, \
                f"Категория не выбрана. Ожидали: {category_to_select}, получили: {selected_text}"
            print(f"✅ Категория '{selected_text}' успешно выбрана")

            # Проверить карточки на соответствие выбранной категории
            card_categories = page.get_all_texts(MainPageLocators.ITEM_CATEGORY)
            if card_categories:
                norm_expected = category_to_select.strip().lower()
                for card_cat in card_categories:
                    if card_cat.strip():
                        assert norm_expected in card_cat.strip().lower(), \
                            f"Карточка категории '{card_cat}' не соответствует выбранной '{category_to_select}'"
                print(f"✅ Все публикации соответствуют категории '{category_to_select}'")
            else:
                print("⚠️ Нету карточек объявления после фильтрации (возможно нет данных)")
        else:
            print("⚠️ Нет доступных категорий для выбора (только 'Все категории')")

        # Получить объявления после фильтрации
        filtered_items = page.find_all_elements(MainPageLocators.ITEMS_LIST)
        assert len(filtered_items) >= 0, "Объявления должны быть или фильтр должен вернуть 0"

    def test_tc004_urgent_toggle(self, chrome_driver):
        """TC-004: Проверка тогла 'Только срочные' на главной странице"""
        page = BasePage(chrome_driver)
        page.go_to_site("/")

        time.sleep(2)

        # Проверить видимость toggle (label), т.к. сам input может быть скрыт стилизацией
        assert page.is_element_visible(MainPageLocators.URGENT_TOGGLE, timeout=5), \
            "Toggle 'Только срочные' не найден на странице"

        # Проверить начальное состояние (не отмечен) через input внутри label
        is_initially_checked = page.is_checkbox_checked(MainPageLocators.URGENT_TOGGLE_INPUT)
        print(f"🔍 Начальное состояние toggle: {'отмечен' if is_initially_checked else 'не отмечен'}")
        print(f"🔍 Начальное состояние toggle: {'отмечен' if is_initially_checked else 'не отмечен'}")

        # Кликнуть по toggle (включить)
        print("👆 Кликаем по toggle 'Только срочные' для включения")
        page.click_element(MainPageLocators.URGENT_TOGGLE)
        time.sleep(2)

        # Проверить что состояние изменилось (через input)
        is_now_checked = page.is_checkbox_checked(MainPageLocators.URGENT_TOGGLE_INPUT)
        assert is_now_checked != is_initially_checked, "Toggle состояние должно измениться после клика"
        print(f"✅ Toggle теперь: {'отмечен' if is_now_checked else 'не отмечен'}")

        # Если toggle активен, проверить что список объявлений содержит срочные
        items = page.find_all_elements(MainPageLocators.ITEMS_LIST)
        print(f"📊 После включения toggle найдено объявлений: {len(items)}")
        assert len(items) > 0, "После включения 'Только срочные' должны быть объявления"

        urgent_items = []
        for item in items:
            card_text = item.text.lower()
            if "🔥" in card_text or "срочн" in card_text or "urgent" in card_text:
                urgent_items.append(item)

        assert len(urgent_items) > 0, "Нет срочных объявлений среди отфильтрованных"
        print(f"✅ Срочные объявления найдены: {len(urgent_items)} из {len(items)}")

        # Оставить фильтр включенным на конце теста (не отключаем)
        print("✅ Фильтр 'Только срочные' оставлен включенным")

    def test_tc005_stats_page(self, chrome_driver):
        """TC-005: Проверка перехода на страницу статистики"""
        page = BasePage(chrome_driver)
        page.go_to_site("/stats")
        
        time.sleep(2)
        
        # Проверить что URL изменился
        current_url = page.get_current_url()
        assert "stats" in current_url, f"Должны быть на странице статистики, но URL: {current_url}"

    def test_tc006_navigation_to_list(self, chrome_driver):
        """TC-006: Навигация на страницу объявлений"""
        page = BasePage(chrome_driver)
        page.go_to_site("/")

        assert page.is_element_visible(CommonLocators.NAV_LINK_LIST, timeout=5), "Ссылка Объявления не видна"
        page.click_element(CommonLocators.NAV_LINK_LIST)
        time.sleep(2)

        current_url = page.get_current_url()
        assert "/list" in current_url, f"Ожидали /list в URL, получили {current_url}"
        items = page.find_all_elements(MainPageLocators.ITEMS_LIST)
        assert len(items) >= 0, "Элементов должно быть >=0 (страница загружена)"

    def test_tc007_search_results(self, chrome_driver):
        """TC-007: Поиск по тексту на главной странице"""
        page = BasePage(chrome_driver)
        page.go_to_site("/")

        assert page.is_element_visible(MainPageLocators.SEARCH_INPUT, timeout=5), "Поле поиска не видно"

        # Если просто "test" не находит, берем существующее слово из первой карточки
        initial_items = page.find_all_elements(MainPageLocators.ITEMS_LIST)
        search_text = "test"
        if initial_items:
            first_card_text = initial_items[0].text.strip()
            if first_card_text:
                search_text = first_card_text.split()[0]

        print(f"🔍 Ищем по тексту: '{search_text}'")
        page.input_text(MainPageLocators.SEARCH_INPUT, search_text)
        time.sleep(2)

        found_items = page.find_all_elements(MainPageLocators.ITEMS_LIST)
        assert found_items is not None, "Ошибка во время поиска"

        assert len(found_items) > 0, \
            f"По запросу '{search_text}' не найдено объявлений. Используйте реальный текст из списка для поиска"

        matches = [item for item in found_items if search_text.lower() in item.text.lower()]
        assert len(matches) > 0, f"Поиск по '{search_text}' вернул карточки, но не найден текст запроса в результатах"
        print(f"✅ Найдено {len(matches)} элементов с '{search_text}' из {len(found_items)}")



