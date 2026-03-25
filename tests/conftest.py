import os
import zipfile
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture(scope="function")
def chrome_driver():
    """Фикстура для Chrome браузера (десктоп)"""
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    driver_path = get_chromedriver_path()
    driver = webdriver.Chrome(
        service=Service(driver_path),
        options=options
    )
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def mobile_driver():
    """Фикстура для мобильного браузера (Chrome с эмуляцией)"""
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=412,915")  # Размер экрана Pixel 5
    options.add_experimental_option("mobileEmulation", {"deviceName": "Pixel 5"})

    driver_path = get_chromedriver_path()
    driver = webdriver.Chrome(
        service=Service(driver_path),
        options=options
    )
    yield driver
    driver.quit()


def get_chromedriver_path() -> str:
    """Универсальное получение пути chromedriver с учетом багов webdriver-manager."""
    explicit = os.getenv("CHROMEDRIVER_PATH")
    if explicit:
        if Path(explicit).is_file():
            return explicit
        raise FileNotFoundError(f"CHROMEDRIVER_PATH задан, но файл не найден: {explicit}")

    installed = ChromeDriverManager().install()
    driver_path = Path(installed)

    # webdriver-manager иногда возвращает путь к THIRD_PARTY_NOTICE-файлу (баг для win64)
    if driver_path.name.lower().endswith("third_party_notices.chromedriver"):
        candidate = driver_path.parent / "chromedriver.exe"
        if candidate.exists():
            return str(candidate)

    # если возвращён путь к папке
    if driver_path.is_dir():
        candidate = driver_path / "chromedriver.exe"
        if candidate.exists():
            return str(candidate)

    # если возвращён путь к .zip, то распакуем по нужному файлу
    if driver_path.suffix.lower() == ".zip" and driver_path.exists():
        with zipfile.ZipFile(driver_path, 'r') as z:
            for name in z.namelist():
                if name.lower().endswith('chromedriver.exe'):
                    target = driver_path.parent / 'chromedriver.exe'
                    z.extract(name, driver_path.parent)
                    return str(target)

    # если всё же это сам exe
    if driver_path.name.lower().endswith('chromedriver.exe') and driver_path.exists():
        return str(driver_path)

    raise FileNotFoundError(
        f"Не удалось найти chromedriver по пути webdriver-manager: {installed}. "
        "Проверьте версию Chrome / пути и переменную среды CHROMEDRIVER_PATH."
    )


def pytest_runtest_logreport(report):
    """Печатаем статус каждого теста после шага call."""
    if report.when == "call":
        if report.outcome == "passed":
            print(f"✅ {report.nodeid} - passed")
        elif report.outcome == "failed":
            print(f"❌ {report.nodeid} - failed")
        elif report.outcome == "skipped":
            print(f"⚠️ {report.nodeid} - skipped")
        else:
            print(f"⚠️ {report.nodeid} - {report.outcome}")


def pytest_sessionfinish(session, exitstatus):
    """Итоговая сводка по запуску тестов."""
    if exitstatus == 0:
        print("\n✅ Все тесты прошли успешно (exitstatus 0)")
    else:
        print(f"\n❌ Тесты завершились с кодом {exitstatus}. Проверьте отчет выше.")

