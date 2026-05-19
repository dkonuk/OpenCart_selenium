
from typing import List, Tuple
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.common.by import By

from pages.account_deleted_page import AccountDeletedPage
from pages.base_page import BasePage
from pages.products_page import ProductsPage
from pages.login_page import LoginPage

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pages.login_page import LoginPage


class HomePage(BasePage):
    """
    Home page with product listings and navigation.

    Features:
    - Header navigation menu
    - Hero carousel/slider
    - Product listings (Featured Items)
    - Category sidebar (Women, Men, Kids)
    - Brands sidebar
    - Footer subscription
    - Recommended items carousel
    """

    # LOCATORS
    _PRODUCTS_LINK = (By.CSS_SELECTOR, "a[href='/products']")
    _LOGO = (By.CSS_SELECTOR, "a[href='/'] img[alt*='Website for automation practice']")
    _FEATURES_ITEMS_HEADING = (By.XPATH, "//h2[contains(@class, 'title') and contains(text(), 'Features Items')]")
    _LOGGED_IN_USER = (By.XPATH, "//li/a[contains(text(), 'Logged in as')]")
    _SIGNUP_LOGIN_BUTTON = (By.XPATH, "//a[contains(text(), 'Signup')]")
    _DELETE_ACCOUNT_BUTTON = (By.XPATH, "//a[contains(text(), 'Delete Account')]")
    _TEST_CASES_LINK = (By.XPATH, "//a[contains(text(), 'Test Cases')]")
    def open(self, path: str = "") -> 'HomePage':

        super().open()
        self.wait_for_page_load()
        return self

    def click_products(self) -> 'ProductsPage':

        self.click(self._PRODUCTS_LINK)
        self.wait_for_page_load()

        from pages.products_page import ProductsPage
        return ProductsPage(self.driver, self.config)

    def is_loaded(self) -> bool:
        """
        Verify home page loaded correctly.

        Returns:
            bool: True if page loaded successfully

        Example:
            home = HomePage(driver, config).open()
            assert home.is_loaded()
        """
        return (
                self.is_element_visible(self._LOGO, timeout=5) and
                self.is_element_visible(self._FEATURES_ITEMS_HEADING, timeout=5)
        )

    def is_logged_in(self) -> bool:
        return self.is_element_visible(self._LOGGED_IN_USER, timeout=5)

    def is_not_logged_in(self) -> bool:
        return not self.is_logged_in()

    def click_signup_login_button(self) -> 'LoginPage':
        self.click(self._SIGNUP_LOGIN_BUTTON)
        self.wait_for_page_load()
        return LoginPage(self.driver, self.config)

    def click_delete_account_button(self) -> 'AccountDeletedPage':
        self.click(self._DELETE_ACCOUNT_BUTTON)
        self.wait_for_page_load()
        return AccountDeletedPage(self.driver, self.config)

    def click_test_cases_link(self) -> 'BasePage':
        self.click(self._TEST_CASES_LINK)
        self.wait_for_page_load()
        return self
