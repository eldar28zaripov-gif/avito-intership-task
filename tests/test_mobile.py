import pytest
import sys
import os
import time

# Добавить родительскую папку в путь для импорта
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.base_page import BasePage
from utils.locators import MainPageLocators


class TestMobileTheme:
    """Тесты для мобильной версии"""

    @pytest.mark.skip(reason="Mobile emulation not supported by ChromeDriver")
    def test_tc006_theme_toggle(self, mobile_driver):
        """TC-006: Проверка переключения между тёмной и светлой темой на мобильной версии"""
        page = BasePage(mobile_driver)
        page.go_to_site("/")
        
        time.sleep(2)
        
        # Проверить наличие переключателя темы
        has_theme_toggle = page.is_element_visible(CommonLocators.THEME_TOGGLE, timeout=5)
        
        if has_theme_toggle:
            # Получить начальный aria-label и текст кнопки
            theme_toggle = page.find_clickable_element(CommonLocators.THEME_TOGGLE)
            initial_aria_label = theme_toggle.get_attribute("aria-label") or ""
            initial_text = theme_toggle.text.strip()

            print(f"🔍 Начальный aria-label: '{initial_aria_label}', текст: '{initial_text}'")

            # Переключить тему
            page.click_element(CommonLocators.THEME_TOGGLE)
            time.sleep(1)

            # Проверить что тема изменилась
            new_aria_label = theme_toggle.get_attribute("aria-label") or ""
            new_text = theme_toggle.text.strip()

            print(f"🔄 После клика aria-label: '{new_aria_label}', текст: '{new_text}'")

            # Тема должна измениться (aria-label или текст)
            assert (initial_aria_label != new_aria_label or initial_text != new_text), \
                f"Тема не изменилась. Было: aria-label='{initial_aria_label}', text='{initial_text}'; Стало: aria-label='{new_aria_label}', text='{new_text}'"

            # Переключить обратно
            page.click_element(CommonLocators.THEME_TOGGLE)
            time.sleep(1)

            # Проверить что вернулась начальная тема
            final_aria_label = theme_toggle.get_attribute("aria-label") or ""
            final_text = theme_toggle.text.strip()

            print(f"🔄 После второго клика aria-label: '{final_aria_label}', текст: '{final_text}'")

            assert (initial_aria_label == final_aria_label or initial_text == final_text), \
                f"Тема не вернулась. Ожидалось: aria-label='{initial_aria_label}', text='{initial_text}'; Получено: aria-label='{final_aria_label}', text='{final_text}'"

