import pytest
from selenium import webdriver
from data import URL_MAIN_PAGES
from pages.main_page import MainPage
from pages.taxi_page import TaxiPage
from pages.order_page import OrderPage


@pytest.fixture #открываем браузер
def browser():
    browser = webdriver.Chrome()
    yield browser
    browser.quit()

@pytest.fixture #заходим на главную страницу сайта
def main_page(browser):
    page = MainPage(browser)
    page.open_url(URL_MAIN_PAGES)
    return page

@pytest.fixture
def taxi_page(browser):
    page = TaxiPage(browser)
    page.open_url(URL_MAIN_PAGES)
    return page

@pytest.fixture
def order_page(browser):
    page = OrderPage(browser)
    page.open_url(URL_MAIN_PAGES)
    return page

