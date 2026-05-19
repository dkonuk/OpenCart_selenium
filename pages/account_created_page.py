from selenium.webdriver.common.by import By
from typing import TYPE_CHECKING

from pages.base_page import BasePage
if TYPE_CHECKING:
    from pages.home_page import HomePage

class AccountCreatedPage(BasePage):
    _ACCOUNT_CREATED_TEXT = (By.CSS_SELECTOR, "[data-qa='account-created']")
    _CONTINUE_BUTTON = (By.CSS_SELECTOR, "[data-qa='continue-button']")

    def _verify_page(self) -> None:
        if not self.is_element_visible(self._ACCOUNT_CREATED_TEXT):
            raise AssertionError(
                f"Expected AccountCreatedPage. Current URL: {self.driver.current_url}"
            )

    def is_account_created_visible(self) -> bool:
        return self.is_element_visible(self._ACCOUNT_CREATED_TEXT)

    def click_continue_button(self) -> 'HomePage':
        from pages.home_page import HomePage
        self.click(self._CONTINUE_BUTTON)
        self.wait_for_page_load()
        return HomePage(self.driver, self.config)