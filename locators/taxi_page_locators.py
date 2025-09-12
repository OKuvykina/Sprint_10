from selenium.webdriver.common.by import By


# локаторы  страницы заказа такси
class TaxiLocators:

    #тарифы такси
    SLEEPY_RATE = (By.XPATH, "//*[@class ='tcard-title' and text()= 'Сонный']")
    WORKING_RATE = (By.XPATH, "//*[@class ='tcard-title' and text()= 'Рабочий']")
    VACATION_RATE = (By.XPATH, "//*[@class ='tcard-title' and text()= 'Отпускной']")
    TALKING_RATE = (By.XPATH, "//*[@class ='tcard-title' and text()= 'Разговорчивый']")
    CONSOLATION_RATE = (By.XPATH, "//*[@class ='tcard-title' and text()= 'Утешительный']")
    GLITTERING_RATE = (By.XPATH, "//*[@class ='tcard-title' and text()= 'Глянцевый']")

    BUTTON_I = (By.XPATH, "//div[@class = 'tcard active']/button[@class ='i-button tcard-i active']")
    DESCRIPTION_RATE = (By.XPATH, "//div[@class ='i-dPrefix' and text()= 'Для деловых особ, которых отвлекают']")

    #блок заказа
    FIELD_TELEPHONE = (By.XPATH, "//*[@class ='np-text' and text()= 'Телефон']")
    FIELD_PAYMENT_METHOD = (By.XPATH, "//*[@class ='pp-text' and text()= 'Способ оплаты']")
    FIELD_COMMENT = (By.XPATH, "//*[@class ='label' and text()= 'Комментарий водителю...']")
    FIELD_REQUIREMENTS_FOR_ORDER =(By.XPATH, "//*[@class ='reqs-head' and text()= 'Требования к заказу']")

