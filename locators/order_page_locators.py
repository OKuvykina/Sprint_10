from selenium.webdriver.common.by import By


# локаторы  страницы заказа такси
class OrderLocators:

    #тарифы такси
    WORKING_RATE = (By.XPATH, "//*[@class ='tcard-title' and text()= 'Рабочий']")
    FIELD_REQUIREMENTS_FOR_ORDER = (By.XPATH, "//*[@class ='reqs-head' and text()= 'Требования к заказу']")
    SLIDER = (By.XPATH, "//*[@class ='slider round']")
    BUTTON_ENTER_NUMBER_AND_ORDER = (By.XPATH, "//*[@class ='smart-button-main' and text()= 'Ввести номер и заказать']")
    PANEL_WAIT = (By.XPATH, "//*[@class ='order-header-title' and text()= 'Поиск машины']")
    SOON_BE_HERE = (By.XPATH, "//*[@class ='order-header-title' and text()= '5 мин.и приедет']")

    NUMBER_CAR =(By.XPATH, "//*[@class ='number']")
    DETAILS = (By.XPATH, "//*[@alt ='burger']")

    ABOUT_TRAVEL = (By.XPATH, "//*[text()= 'Еще про поездку']")
    PRICE_TRAVEL_BEFORE = (By.XPATH, "//*[@class ='tcard-price']")
    PRICE_TRAVEL_AFTER = (By.XPATH, "//div[text()='Еще про поездку']//following::div")

    CANCEL = (By.XPATH, "//*[text()= 'Отменить']")

    TITLE = (By.XPATH, "//*[text()= '& nbsp; & nbsp; & nbsp; & nbsp; & nbsp; & nbsp;Учебный тренажёр ']")
