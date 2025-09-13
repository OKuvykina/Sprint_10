import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainLocators
from locators.taxi_page_locators import TaxiLocators


# класс страницы заказа такси
class TaxiPage(BasePage):

    @allure.step('Заказ тарифа Такси. '
                 'Ввести два разных предустановленных адреса в поля "Откуда" и "Куда", '
                 'выбрать вид маршрута Быстрый, нажать кнопку Вызвать такси')
    def press_the_button_call_a_taxi(self):
        self.add_text_to_element(MainLocators.FROM, 'Хамовнический вал, 34')
        self.add_text_to_element(MainLocators.TO, 'Зубовский бульвар, 37')
        self.click_to_element(MainLocators.BUTTON_CALL_A_TAXI)

    @allure.step('Заказ тарифа Такси. '
                 'текст по кнопке i')
    def text_from_button_i(self):
        self.click_to_element(TaxiLocators.BUTTON_I)
        description = self.get_text_from_element(TaxiLocators.DESCRIPTION_RATE)
        print(description)
        return description

