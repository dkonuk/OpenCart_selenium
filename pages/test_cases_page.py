from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class TestCasesPage(BasePage):
    _TEST_CASES_TEXT = (By.XPATH, "//h2[text()='Test Cases']")

    def is_test_cases_visible(self) -> bool:
        return self.is_element_visible(self._TEST_CASES_TEXT)
