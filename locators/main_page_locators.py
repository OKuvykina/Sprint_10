from selenium.webdriver.common.by import By


# локаторы главной страницы
class MainLocators:

    #поле откуда
    FROM = (By.XPATH, "//*[contains(@class, 'label') and text()='Откуда']/preceding-sibling::input")

    #поле куда
    TO = (By.XPATH, "//*[contains(@class, 'label') and text()='Куда']/preceding-sibling::input")

    #для проверки маршрута на карте
    POINT_A = (By.XPATH, "//*[text()='Зубовский бульвар, 37']")
    POINT_B = (By.XPATH, "//*[text()='улица Хамовнический Вал, 34']")

    #блок с выбором маршрута

    TEXT_FREE = (By.XPATH, "//*[contains(@class, 'text') and text()='Авто Бесплатно']")
    TEXT_ZERO = (By.XPATH, "//*[contains(@class, 'duration') and text()='В пути 0 мин.']")
    TEXT_PRICE = (By.XPATH, "//*[@class='text']")
    TEXT_TIME = (By.XPATH, "//*[@class='duration']")

    #вкладки
    TAB_OPTIMAL = (By.XPATH, "//*[text()='Оптимальный']")
    TAB_MINE = (By.XPATH, "//*[text()='Свой']")

    # Машина, Пешком, Велосипед, Самокат, Драйв
    CARE = (By.XPATH, "//*[contains(@src, '/static/media/car') and (@class='type-icon')]")
    FOOT = (By.XPATH, "//*[contains(@src, '/static/media/walk.d33bf83c.svg') and (@class='type-icon')]")
    BICYCLE = (By.XPATH, "//*[contains(@src, '/static/media/bike.fb41c762.svg') and (@class='type-icon')]")
    SCOOTER = (By.XPATH, "//*[contains(@src, '/static/media/scooter.cf9bb57e.svg') and (@class='type-icon')]")
    DRIVE = (By.XPATH, "//*[contains(@src, '/static/media/drive.fa5137d7.svg') and (@class='type-icon')]")

    #кнопка такси
    BUTTON_CALL_A_TAXI = (By.XPATH, "//*[text()='Вызвать такси']")
    BUTTON_RESERVED = (By.XPATH, "//*[text()='Забронировать']")










