import pytest
from selenium import webdriver
from pages.faq_page import FAQPage
from locators.locators import FAQLocators

class TestFAQ:
    @pytest.fixture
    def driver(self):
        driver = webdriver.Chrome()
        driver.get("https://qa-scooter.praktikum-services.ru/")
        yield driver
        driver.quit()

    @pytest.fixture
    def faq_page(self, driver):
        return FAQPage(driver)

    def test_question_1(self, faq_page):

        faq_page.click_question(FAQLocators.QUESTION_1_ARROW)
        assert faq_page.is_answer_visible(FAQLocators.ANSWER_1_TEXT)
        expected_text = "Сутки — 400 рублей. Оплата курьеру — наличными или картой."
        assert faq_page.get_answer_text(FAQLocators.ANSWER_1_TEXT) == expected_text

    def test_question_2(self, faq_page):

        faq_page.click_question(FAQLocators.QUESTION_2_ARROW)
        assert faq_page.is_answer_visible(FAQLocators.ANSWER_2_TEXT)
        expected_text = "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим."
        assert faq_page.get_answer_text(FAQLocators.ANSWER_2_TEXT) == expected_text

    def test_question_3(self, faq_page):

        faq_page.click_question(FAQLocators.QUESTION_3_ARROW)
        assert faq_page.is_answer_visible(FAQLocators.ANSWER_3_TEXT)
        expected_text = "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30."
        assert faq_page.get_answer_text(FAQLocators.ANSWER_3_TEXT) == expected_text

    def test_question_4(self, faq_page):

        faq_page.click_question(FAQLocators.QUESTION_4_ARROW)
        assert faq_page.is_answer_visible(FAQLocators.ANSWER_4_TEXT)
        expected_text = "Только начиная с завтрашнего дня. Но скоро станем расторопнее."
        assert faq_page.get_answer_text(FAQLocators.ANSWER_4_TEXT) == expected_text

    def test_question_5(self, faq_page):

        faq_page.click_question(FAQLocators.QUESTION_5_ARROW)
        assert faq_page.is_answer_visible(FAQLocators.ANSWER_5_TEXT)
        expected_text = "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010."
        assert faq_page.get_answer_text(FAQLocators.ANSWER_5_TEXT) == expected_text

    def test_question_6(self, faq_page):

        faq_page.click_question(FAQLocators.QUESTION_6_ARROW)
        assert faq_page.is_answer_visible(FAQLocators.ANSWER_6_TEXT)
        expected_text = "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится."
        assert faq_page.get_answer_text(FAQLocators.ANSWER_6_TEXT) == expected_text

    def test_question_7(self, faq_page):
   
        faq_page.click_question(FAQLocators.QUESTION_7_ARROW)
        assert faq_page.is_answer_visible(FAQLocators.ANSWER_7_TEXT)
        expected_text = "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои."
        assert faq_page.get_answer_text(FAQLocators.ANSWER_7_TEXT) == expected_text

    def test_question_8(self, faq_page):

        faq_page.click_question(FAQLocators.QUESTION_8_ARROW)
        assert faq_page.is_answer_visible(FAQLocators.ANSWER_8_TEXT)
        expected_text = "Да, обязательно. Всем самокатов! И Москве, и Московской области."
        assert faq_page.get_answer_text(FAQLocators.ANSWER_8_TEXT) == expected_text 