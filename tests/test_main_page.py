import allure
import pytest
from locators.main_page_locators import MainLocators

class TestMainPage:

    @allure.title('Тест на отрисовку маршрута')
    @allure.description('При вводе двух разных предустановленных адресов в поля "Откуда" и "Куда"'
                 ' на карте отображаются две точки начала и конца маршрута')
    def test_two_point(self, main_page):
        route = main_page.drawing_a_route_point_A_point_B()
        assert route == 'точка А: Зубовский бульвар, 37, точка В: улица Хамовнический Вал, 34'

    @allure.title('Тест Отрисовка блока с выбором маршрута')
    @allure.description('При вводе двух разных предустановленных адресов в поля "Откуда" '
                        'и "Куда" под выбором адресов отображается блок с выбором маршрута')
    def test_route_drawing_block(self, main_page):
        title = main_page.drawing_a_route_different_addresses()
        assert title == 'Такси ~ 188 руб. В пути 3 мин.'

    @allure.title('Тест Отрисовка блока с выбором маршрута')
    @allure.description('При вводе одинакового адреса в поля "Откуда" и "Куда" под '
                        'выбором адресов отображается блок с выбором маршрута с текстом '
                        '"Авто Бесплатно В пути 0 мин')
    def test_drawing_same_route(self, main_page):
        title = main_page.drawing_a_route_same_addresses()
        assert title == 'Авто Бесплатно В пути 0 мин.'

    @allure.title('Тест Подготовка к заказу такси')
    @allure.description('Подготовка к заказу такси. Ввести два разных предустановленных адреса '
                        'в поля "Откуда" и "Куда"'
                        'При переключении между видами маршрута (Оптимальный\Быстрый) происходит '
                        'смена активного таба и пересчет времени и стоимости маршрута')
    def test_price_and_time_different(self, main_page):
        price_quickly = main_page.drawing_a_route_different_addresses()
        price_optimal = main_page.switch_tab_to_optimal()
        assert price_quickly != price_optimal

    @allure.title('Тест Подготовка к заказу такси')
    @allure.description('При переключении на вид маршрута Свой происходит смена активного таба и '
                        'становятся активны типы передвижения (Машина, Пешком, Такси, Велосипед, '
                        'Самокат, Драйв)')
    #Машина, Пешком, Такси, Велосипед, Самокат, Драйв
    @pytest.mark.parametrize(
        'type_of_movement, text',
        [
            (MainLocators.CARE, 'Авто'),
            (MainLocators.FOOT, 'Пешком'),
            (MainLocators.BICYCLE, 'Велосипед'),
            (MainLocators.SCOOTER, 'Самокат'),
            (MainLocators.DRIVE, 'Драйв')
        ]
    )
    def test_active_new_type_of_movement(self, main_page, type_of_movement, text):
        main_page.drawing_a_route_different_addresses()
        main_page.click_to_element(MainLocators.TAB_MINE)
        main_page.wait_element(type_of_movement)
        main_page.click_to_element(type_of_movement)
        assert text in main_page.get_text_from_element(MainLocators.TEXT_PRICE)

    @allure.title('Тест При выборе вида маршрута Быстрый активна кнопка Вызвать такси')
    @allure.description('При выборе вида маршрута Быстрый активна кнопка Вызвать такси')
    def test_button_call_a_taxi(self, main_page):
        title = main_page.button_call_a_taxi()
        assert title == 'Вызвать такси'

    @allure.title('Тест При выборе вида маршрута Быстрый активна кнопка Вызвать такси')
    @allure.description('При выборе вида маршрута Быстрый активна кнопка Вызвать такси')
    def test_button_reserved(self, main_page):
        title = main_page.button_reserved()
        assert title == 'Забронировать'