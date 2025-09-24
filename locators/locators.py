from selenium.webdriver.common.by import By

class FAQLocators:

    QUESTION_1_ARROW = (By.ID, "accordion__heading-0")
    ANSWER_1_TEXT = (By.ID, "accordion__panel-0")
    
    QUESTION_2_ARROW = (By.ID, "accordion__heading-1")
    ANSWER_2_TEXT = (By.ID, "accordion__panel-1")
    
    QUESTION_3_ARROW = (By.ID, "accordion__heading-2")
    ANSWER_3_TEXT = (By.ID, "accordion__panel-2")
    
    QUESTION_4_ARROW = (By.ID, "accordion__heading-3")
    ANSWER_4_TEXT = (By.ID, "accordion__panel-3")
    
    QUESTION_5_ARROW = (By.ID, "accordion__heading-4")
    ANSWER_5_TEXT = (By.ID, "accordion__panel-4")
    
    QUESTION_6_ARROW = (By.ID, "accordion__heading-5")
    ANSWER_6_TEXT = (By.ID, "accordion__panel-5")
    
    QUESTION_7_ARROW = (By.ID, "accordion__heading-6")
    ANSWER_7_TEXT = (By.ID, "accordion__panel-6")
    
    QUESTION_8_ARROW = (By.ID, "accordion__heading-7")
    ANSWER_8_TEXT = (By.ID, "accordion__panel-7")

class MainPageLocators:
    UPPER_ORDER_BUTTON = (By.CSS_SELECTOR, ".Button_Button__ra12g")
    LOWER_ORDER_BUTTON = (By.CSS_SELECTOR, ".Button_Middle__1CSJM")
    SCOOTER_LOGO = (By.CLASS_NAME, "Header_LogoScooter__3lsAR")
    YANDEX_LOGO = (By.CLASS_NAME, "Header_LogoYandex__3TSOI")

class OrderPageLocators:

    NAME_INPUT = (By.NAME, "name")
    SURNAME_INPUT = (By.NAME, "surname")
    ADDRESS_INPUT = (By.NAME, "address")
    METRO_INPUT = (By.NAME, "metro")
    PHONE_INPUT = (By.NAME, "phone")
    NEXT_BUTTON = (By.CSS_SELECTOR, ".Button_Button__ra12g")

    DATE_INPUT = (By.NAME, "date")
    RENTAL_DROPDOWN = (By.CLASS_NAME, "Dropdown-control")
    COLOR_BLACK = (By.ID, "black")
    COLOR_GREY = (By.ID, "grey")
    COMMENT_INPUT = (By.NAME, "comment")
    ORDER_BUTTON = (By.XPATH, "//button[text()='Заказать']")
    CONFIRM_BUTTON = (By.XPATH, "//button[text()='Да']")
    SUCCESS_MESSAGE = (By.CLASS_NAME, "Order_ModalHeader__3FDaJ")