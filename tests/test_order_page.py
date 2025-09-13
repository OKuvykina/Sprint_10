import allure
import pytest
from locators.order_page_locators import OrderLocators


class TestOrderPage:

    @allure.title('Теструем заказ такси по тарифу Рабочий')
    @allure.description('Выбираем тариф Рабочий, включаем чекбокс Столик для ноутбука, '
                        'нажимаем кнопку Ввести номер и заказать - Появляется окно ожидания машины '
                        '(проверить элементы по ТЗ)')

    def test_take_order_and_wait_car(self, order_page):
        order_page.press_the_button_call_a_taxi()
        text_wait = order_page.take_an_order_work_rate()
        assert text_wait == 'Поиск машины'

    @allure.title('Теструем заказ такси по тарифу Рабочий')
    @allure.description('Дождаться окончания таймера поиска машины - '
                        'Отображается окно совершенного заказа')

    def test_take_order_success(self, order_page):
        order_page.press_the_button_call_a_taxi()
        order_page.take_an_order_work_rate()
        text_number_car = order_page.wait_order()
        assert text_number_car != ''

    @allure.title('Тест на детали заказа')
    @allure.description('Нажать кнопку Детали в блоке Еще про поездку - '
                        'Указана стоимость, которая была при выборе тарифа')

    def test_take_order_and_compare_the_price(self, order_page):
        order_page.press_the_button_call_a_taxi()
        price_before = order_page.get_text_from_element(OrderLocators.PRICE_TRAVEL_BEFORE)
        price_before = price_before[:-2]
        print(price_before)
        order_page.take_an_order_work_rate()
        order_page.wait_order()
        price_after = order_page.press_details()
        assert price_before in price_after

    @pytest.mark.xfail(reason="Не работает кнопка Отменить")
    @allure.title('Тест Нажать кнопку Отмена - ТЕСТ ВАЛИТСЯ - БАГ')
    @allure.description('Нажать кнопку Отмена - Окно закрывается')

    def test_take_order_and_close(self, order_page):
        order_page.press_the_button_call_a_taxi()
        order_page.take_an_order_work_rate()
        order_page.wait_order()
        main_title = order_page.close_order()
        assert main_title == 'Учебный тренажёр'