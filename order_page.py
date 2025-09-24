from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators.locators import MainPageLocators, OrderPageLocators

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = "https://qa-scooter.praktikum-services.ru/"

    def find_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def click_element(self, locator):
        element = self.find_element(locator)
        element.click()

    def input_text(self, locator, text):
        element = self.find_element(locator)
        element.send_keys(text)

class MainPage(BasePage):
    def click_order_button(self, button_position="upper"):
        if button_position == "upper":
            self.click_element(MainPageLocators.UPPER_ORDER_BUTTON)
        else:
            self.click_element(MainPageLocators.LOWER_ORDER_BUTTON)

    def click_scooter_logo(self):
        self.click_element(MainPageLocators.SCOOTER_LOGO)

    def click_yandex_logo(self):
        self.click_element(MainPageLocators.YANDEX_LOGO)

class OrderPage(BasePage):
    def fill_first_form(self, user_data):
        self.input_text(OrderPageLocators.NAME_INPUT, user_data["name"])
        self.input_text(OrderPageLocators.SURNAME_INPUT, user_data["surname"])
        self.input_text(OrderPageLocators.ADDRESS_INPUT, user_data["address"])
        self.input_text(OrderPageLocators.METRO_INPUT, user_data["metro"])
        self.input_text(OrderPageLocators.PHONE_INPUT, user_data["phone"])
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    def fill_second_form(self, user_data):
        self.input_text(OrderPageLocators.DATE_INPUT, user_data["delivery_date"])
        self.click_element(OrderPageLocators.RENTAL_DROPDOWN)
        self.click_element((By.XPATH, f"//div[text()='{user_data['rental_period']}']"))
        self.click_element(
            OrderPageLocators.COLOR_BLACK 
            if user_data["color"] == "black" 
            else OrderPageLocators.COLOR_GREY
        )
        self.input_text(OrderPageLocators.COMMENT_INPUT, user_data["comment"])
        self.click_element(OrderPageLocators.ORDER_BUTTON)
        self.click_element(OrderPageLocators.CONFIRM_BUTTON)

    def get_success_message(self):
        return self.find_element(OrderPageLocators.SUCCESS_MESSAGE).text