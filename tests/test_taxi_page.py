import allure
import pytest
from selenium.webdriver.common.by import By

from locators.taxi_page_locators import TaxiLocators


class TestTaxiPage:

    @allure.title('Тест Открывается форма заказа со всеми 6 тарифами по ТЗ')
    @allure.description('Открывается форма заказа со всеми 6 тарифами по ТЗ')
    @pytest.mark.parametrize(
        'type_of_taxi, text',
        [
            (TaxiLocators.SLEEPY_RATE, 'Сонный'),
            (TaxiLocators.WORKING_RATE, 'Рабочий'),
            (TaxiLocators.VACATION_RATE, 'Отпускной'),
            (TaxiLocators.TALKING_RATE, 'Разговорчивый'),
            (TaxiLocators.CONSOLATION_RATE, 'Утешительный'),
            (TaxiLocators.GLITTERING_RATE, 'Глянцевый')
        ]
    )


    def test_form_call_a_taxi_six_elements(self, taxi_page, type_of_taxi, text):
        taxi_page.press_the_button_call_a_taxi()
        taxi_page.find_element_with_wait(type_of_taxi)
        name_rate = taxi_page.get_text_from_element(type_of_taxi)
        assert name_rate == text

    @allure.title('Тест Открывается форма заказа c тарифами, один из них активный')
    @allure.description('Открывается форма заказа со всеми 6 тарифами по ТЗ, один из них активный')
    def test_form_call_a_taxi_one_active(self, taxi_page):
        taxi_page.press_the_button_call_a_taxi()
        find = taxi_page.find_element_with_wait((By.XPATH, "//*[@class ='tcard active']"))
        assert find != None

    @allure.title('Тест форма заказа c тарифами')
    @allure.description('При наведении на иконку i в правом верхнем углу каждого тарифа отображается '
                        'всплывающее окно с описанием тарифа, описание тарифа соответствует ТЗ')
    def test_form_call_a_taxi_one_active(self, taxi_page):
        taxi_page.press_the_button_call_a_taxi()
        description = taxi_page.text_from_button_i()
        assert description == 'Для деловых особ, которых отвлекают'

    @allure.title('Тест Открывается форма заказа со всеми 6 тарифами по ТЗ')
    @allure.description('Под тарифами отображается блок с полями Телефон, Способ оплаты, '
                        'Комментарий водителю, Требования к заказу Заказ тарифа Такси.')
    @pytest.mark.parametrize(
        'field, text',
        [
            (TaxiLocators.FIELD_TELEPHONE, 'Телефон'),
            (TaxiLocators.FIELD_PAYMENT_METHOD, 'Способ оплаты'),
            (TaxiLocators.FIELD_COMMENT, 'Комментарий водителю...'),
            (TaxiLocators.FIELD_REQUIREMENTS_FOR_ORDER, 'Требования к заказу')
        ]
    )
    def test_form_call_a_taxi_one_active(self, taxi_page, field, text):
        taxi_page.press_the_button_call_a_taxi()
        description = taxi_page.get_text_from_element(field)
        assert description == text

