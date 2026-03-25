- **Ответ на первое задание:** [bug_report.md](bug_report.md) — отчет об обнаруженных багах 


# UI Тесты для Платформы Модерации Объявлений

Проект с автоматизированными UI тестами для демо-сайта платформы модерации объявлений (Avito-like).

**Тестируемый сайт:** https://cerulean-praline-8e5aa6.netlify.app  

## Структура проекта

```
├── tests/
│   ├── conftest.py                 # Фикстуры для браузеров
│   ├── test_desktop.py             # Тесты для десктопной версии
│   ├── test_mobile.py              # Тесты для мобильной версии
│   ├── pages/
│   │   └── main_page.py            # Page Object для главной страницы
│   └── utils/
│       ├── base_page.py            # Базовый класс для страниц
│       └── locators.py             # Селекторы элементов
├── TESTCASES.md                    # Описание тест-кейсов
├── BUGS.md                         # Найденные баги
├── requirements.txt                # Зависимости
└── README.md                       # Этот файл
```

## Установка

1. Установите Python 3.8+ и pip.
2. Установите Google Chrome.
3. Создайте виртуальное окружение:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
4. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

## Запуск тестов

- Все тесты: `pytest tests/ -v`
- Десктоп: `pytest tests/test_desktop.py -v`
- Мобильные: `pytest tests/test_mobile.py -v`
- Конкретный тест: `pytest tests/test_desktop.py::TestDesktopMainPage::test_tc001_price_range_filter -v`

## Тест-кейсы и баги

- Подробные тест-кейсы: [TESTCASES.md](TESTCASES.md)
- Найденные баги: [BUGS.md](BUGS.md)
