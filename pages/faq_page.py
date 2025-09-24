from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import FAQLocators

class FAQPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click_question(self, question_locator):
        question = self.wait.until(
            EC.element_to_be_clickable(question_locator)
        )
        question.click()

    def get_answer_text(self, answer_locator):
        answer = self.wait.until(
            EC.visibility_of_element_located(answer_locator)
        )
        return answer.text

    def is_answer_visible(self, answer_locator):
        answer = self.wait.until(
            EC.presence_of_element_located(answer_locator)
        )
        return answer.is_displayed()