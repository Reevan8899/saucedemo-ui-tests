import os

import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from demo_accounts import DEMO_PASSWORD, STANDARD_USER
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def pytest_addoption(parser):
    parser.addoption("--headed", action="store_true", help="Запускать Chrome с видимым окном")


@pytest.fixture(scope="function")
def driver(pytestconfig):
    options = Options()
    if not pytestconfig.getoption("--headed"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")

    browser = webdriver.Chrome(options=options)
    try:
        browser.set_page_load_timeout(30)
        allure.dynamic.label("worker", os.environ.get("PYTEST_XDIST_WORKER", "master"))
        allure.dynamic.label("browser_version", browser.capabilities["browserVersion"])
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def inventory(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(STANDARD_USER, DEMO_PASSWORD)
    inventory_page = InventoryPage(driver)
    inventory_page.wait_loaded()
    return inventory_page
