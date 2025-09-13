import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainLocators


# класс главной страницы
class MainPage(BasePage):

    @allure.step('ввод двух разных предустановленных адресов в поля "Откуда" и "Куда",'
                 'возвращает точку А и точку В')
    def drawing_a_route_point_A_point_B(self):
        self.add_text_to_element(MainLocators.FROM, 'Хамовнический вал, 34')
        self.add_text_to_element(MainLocators.TO, 'Зубовский бульвар, 37')
        TEXT = f'точка А: {self.get_text_from_element(MainLocators.POINT_A)}, точка В: {self.get_text_from_element(MainLocators.POINT_B)}'
        return TEXT

    @allure.step('ввод двух разных предустановленных адресов в поля "Откуда" и "Куда",'
                 'возвращает цену и время')
    def drawing_a_route_different_addresses(self):
        self.add_text_to_element(MainLocators.FROM, 'Хамовнический вал, 34')
        self.add_text_to_element(MainLocators.TO, 'Зубовский бульвар, 37')
        TEXT = f'{self.get_text_from_element(MainLocators.TEXT_PRICE)} {self.get_text_from_element(MainLocators.TEXT_TIME)}'
        return TEXT

    @allure.step('переключить вкладку между видами маршрута (Оптимальный\Быстрый)')
    def switch_tab_to_optimal(self):
        self.click_to_element(MainLocators.TAB_OPTIMAL)
        price_optimal = f'{self.get_text_from_element(MainLocators.TEXT_PRICE)} {self.get_text_from_element(MainLocators.TEXT_TIME)}'
        return price_optimal


    @allure.step('ввод двух одинаковых адресов в поля "Откуда" и "Куда"')
    def drawing_a_route_same_addresses(self):

        self.add_text_to_element(MainLocators.FROM, 'Хамовнический вал, 34')
        self.add_text_to_element(MainLocators.TO, 'Хамовнический вал, 34')
        TEXT = f'{self.get_text_from_element(MainLocators.TEXT_FREE)} {self.get_text_from_element(MainLocators.TEXT_ZERO)}'
        return TEXT

    @allure.step('кнопка такси')
    def button_call_a_taxi(self):
        self.add_text_to_element(MainLocators.FROM, 'Хамовнический вал, 34')
        self.add_text_to_element(MainLocators.TO, 'Зубовский бульвар, 37')
        TEXT = self.get_text_from_element(MainLocators.BUTTON_CALL_A_TAXI)
        return TEXT

    def button_reserved(self):
        self.add_text_to_element(MainLocators.FROM, 'Хамовнический вал, 34')
        self.add_text_to_element(MainLocators.TO, 'Зубовский бульвар, 37')
        self.click_to_element(MainLocators.TAB_MINE)
        self.click_to_element(MainLocators.DRIVE)
        TEXT = self.get_text_from_element(MainLocators.BUTTON_RESERVED)
        return TEXT


