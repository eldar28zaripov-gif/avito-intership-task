from selenium.webdriver.common.by import By


class MainPageLocators:
    """Локаторы для главной страницы"""

    # Фильтры диапазона цен (реактивные, без кнопки)
    PRICE_MIN_INPUT = (By.CSS_SELECTOR, 'input._filters__input_1iunh_20[placeholder="От"]')
    PRICE_MAX_INPUT = (By.CSS_SELECTOR, 'input._filters__input_1iunh_20[placeholder="До"]')
    
    # Фильтр категории в боковом sidebar (контекст label "Категория")
    CATEGORY_FILTER_SELECT = (By.XPATH, '//div[label[contains(text(), "Категория")]]//select')

    # Toggle "Только срочные"
    #  Пример DOM:
    #  <label class="_urgentToggle_h1vv9_1">
    #      <input class="_urgentToggle__input_h1vv9_14" type="checkbox">
    #      <span class="_urgentToggle__slider_h1vv9_21"></span>
    #      <span class="_urgentToggle__label_h1vv9_51">🔥 Только срочные</span>
    #  </label>
    URGENT_TOGGLE = (By.CSS_SELECTOR, 'label._urgentToggle_h1vv9_1')
    URGENT_TOGGLE_INPUT = (By.CSS_SELECTOR, 'label._urgentToggle_h1vv9_1 input[type="checkbox"]')
    URGENT_LABEL = (By.CSS_SELECTOR, 'label._urgentToggle_h1vv9_1 ._urgentToggle__label_h1vv9_51')

    # Сортировка (верхний блок)
    SORT_SELECT = (By.XPATH, '//div[label[contains(text(), "Сортировать по")]]//select')

    # Общее CATEGORY_SELECT можно оставить для совместимости
    CATEGORY_SELECT = CATEGORY_FILTER_SELECT
    
    # Элементы объявлений
    ITEMS_LIST = (By.CSS_SELECTOR, '[class*="_card"]')  # Контейнер карточки
    ITEM_PRICE = (By.CSS_SELECTOR, 'div._card__price_15fhn_241')  # Цена в карточке
    ITEM_CATEGORY = (By.CSS_SELECTOR, 'div._card__category_15fhn_259')  # Категория в карточке
    ITEM_TITLE = (By.CSS_SELECTOR, '[class*="_card__title"]')
    
    # Поиск
    SEARCH_INPUT = (By.CSS_SELECTOR, 'input._filters__input_1iunh_20[placeholder*="Введите"]')


class StatsPageLocators:
    """Локаторы для страницы статистики"""

    REFRESH_BUTTON = (By.XPATH, '//button[contains(text(), "Обновить")]')
    STOP_TIMER_BUTTON = (By.XPATH, '//button[contains(text(), "Остановить")] | //button[contains(text(), "Stop")]')
    START_TIMER_BUTTON = (By.XPATH, '//button[contains(text(), "Запустить")] | //button[contains(text(), "Start")]')
    TIMER_DISPLAY = (By.CSS_SELECTOR, '[class*="timer"], .timer, [class*="countdown"]')
    STATS_CONTAINER = (By.CSS_SELECTOR, '[class*="stats"], .stats, [class*="statistics"]')


class ItemPageLocators:
    """Локаторы для страницы карточки объявления"""

    ITEM_TITLE = (By.CSS_SELECTOR, 'h1, [class*="title"]')
    ITEM_DESCRIPTION = (By.CSS_SELECTOR, '[class*="description"], .description')
    ITEM_PRICE = (By.CSS_SELECTOR, '[class*="price"], .price')
    APPROVE_BUTTON = (By.XPATH, '//button[contains(text(), "Одобрить")] | //button[contains(@class, "approve")]')
    REJECT_BUTTON = (By.XPATH, '//button[contains(text(), "Отклонить")] | //button[contains(@class, "reject")]')


class CommonLocators:
    """Общие локаторы для всех страниц"""

    THEME_TOGGLE = (By.CSS_SELECTOR, 'button._themeToggle_127us_1')
    NAV_LINK_LIST = (By.XPATH, '//a[contains(text(), "Объявления")] | //a[contains(text(), "Список")]')
    HEADER = (By.CSS_SELECTOR, 'header, nav, [role="banner"]')
    NAV_LINK_STATS = (By.XPATH, '//a[contains(., "Статистика")] | //a[contains(., "Stats")]')
    NAV_LINK_LIST = (By.XPATH, '//a[contains(., "Объявления")] | //a[contains(., "Список")] | //a[contains(., "List")]')
    NAV_LINK_HOME = (By.XPATH, '//a[contains(., "Главная")] | //a[contains(., "Home")]')
