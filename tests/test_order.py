from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
import pytest
from order_page import MainPage, OrderPage


class TestScooterOrder:
    @pytest.fixture
    def driver(self):
        driver = webdriver.Chrome()
        driver.get("https://qa-scooter.praktikum-services.ru/")
        yield driver
        driver.quit()

    @pytest.fixture
    def test_data(self):
        return [
            {
                "name": "Иван",
                "surname": "Петров",
                "address": "ул. Ленина, 10",
                "metro": "Сокольники",
                "phone": "+79991234567",
                "delivery_date": "30.12.2023",
                "rental_period": "двое суток",
                "color": "black",
                "comment": "Позвонить за час"
            },
            {
                "name": "Анна",
                "surname": "Иванова",
                "address": "Проспект Мира, 100",
                "metro": "ВДНХ",
                "phone": "+79995556677",
                "delivery_date": "01.01.2024",
                "rental_period": "сутки",
                "color": "grey",
                "comment": "Домофон не работает"
            }
        ]

    def test_order_flow(self, driver, test_data):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        for data in test_data:

            main_page.click_order_button("upper")
            order_page.fill_first_form(data)
            order_page.fill_second_form(data)
            assert "Заказ оформлен" in order_page.get_success_message()
            
            driver.get("https://qa-scooter.praktikum-services.ru/")

            main_page.click_order_button("lower")
            order_page.fill_first_form(data)
            order_page.fill_second_form(data)
            assert "Заказ оформлен" in order_page.get_success_message()

            driver.get("https://qa-scooter.praktikum-services.ru/")

    def test_logos(self, driver):
        main_page = MainPage(driver)

        main_page.click_scooter_logo()
        assert driver.current_url == "https://qa-scooter.praktikum-services.ru/"

        main_page.click_yandex_logo()
        new_window = driver.window_handles[-1]
        driver.switch_to.window(new_window)
        WebDriverWait(driver, 10).until(
            lambda driver: "dzen.ru" in driver.current_url
        )
        assert "dzen.ru" in driver.current_url