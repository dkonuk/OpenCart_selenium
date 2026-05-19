from selenium.webdriver.common.by import By
from typing import TYPE_CHECKING

from pages.base_page import BasePage

if TYPE_CHECKING:
    from pages.home_page import HomePage


class AccountDeletedPage(BasePage):
    _ACCOUNT_DELETED_TEXT = (By.XPATH, "//h2[text()='Account Deleted!']")
    _CONTINUE_BUTTON = (By.CSS_SELECTOR, "[data-qa='continue-button']")

    def is_account_deleted_visible(self) -> bool:
        return self.is_element_visible(self._ACCOUNT_DELETED_TEXT)

    def click_continue_button(self) -> 'HomePage':
        from pages.home_page import HomePage
        self.click(self._CONTINUE_BUTTON)
        self.wait_for_page_load()
        return HomePage(self.driver, self.config)