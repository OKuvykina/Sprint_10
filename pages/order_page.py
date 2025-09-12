import allure
import pytest
from pages.base_page import BasePage
from locators.main_page_locators import MainLocators
from locators.order_page_locators import OrderLocators


# класс страницы заказа такси
class OrderPage(BasePage):

    @allure.step('Заказ тарифа Такси. '
                 'Ввести два разных предустановленных адреса в поля "Откуда" и "Куда", '
                 'выбрать вид маршрута Быстрый, нажать кнопку Вызвать такси')
    def press_the_button_call_a_taxi(self):
        self.add_text_to_element(MainLocators.FROM, 'Хамовнический вал, 34')
        self.add_text_to_element(MainLocators.TO, 'Зубовский бульвар, 37')
        self.click_to_element(MainLocators.BUTTON_CALL_A_TAXI)

    @allure.step('Выбираем тариф Рабочий, включаем чекбокс Столик для ноутбука, '
                 'нажимаем кнопку Ввести номер и заказать - '
                 'Появляется окно ожидания машины')
    def take_an_order_work_rate(self):
        self.click_to_element(OrderLocators.WORKING_RATE)
        self.scroll_to_element(OrderLocators.FIELD_REQUIREMENTS_FOR_ORDER)
        self.click_to_element(OrderLocators.FIELD_REQUIREMENTS_FOR_ORDER)
        self.scroll_to_element(OrderLocators.SLIDER)
        self.click_to_element(OrderLocators.SLIDER)
        self.click_to_element(OrderLocators.BUTTON_ENTER_NUMBER_AND_ORDER)
        return self.get_text_from_element(OrderLocators.PANEL_WAIT)

    @allure.step('Дождаться окна заказа')
    def wait_order(self):
        self.wait_not_element(OrderLocators.PANEL_WAIT)
        return self.get_text_from_element(OrderLocators.NUMBER_CAR)

    @allure.step('посмотреть в деталях заказа цену')
    def press_details(self):
        self.click_to_element(OrderLocators.DETAILS)
        return self.get_text_from_element(OrderLocators.PRICE_TRAVEL_AFTER)

    @pytest.mark.xfail(reason="Не работает кнопка Отменить")
    @allure.step('Нажать Отменить')
    def close_order(self):
        self.click_to_element(OrderLocators.CANCEL)
        return self.get_text_from_element(OrderLocators.TITLE)
