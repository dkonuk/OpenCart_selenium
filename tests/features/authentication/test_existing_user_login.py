from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.home_page import HomePage
from pages.login_page import LoginPage
from fixtures.test_users import EXISTING_USER

class TestCorrectExistingUserLogin:
    def test_correct_login_existing_user(self, driver, test_config) -> None:
        print("HELLO FROM LAPTOP")
        login_page = LoginPage(driver, test_config)
        login_page.open()
        login_page.enter_email(EXISTING_USER["email"])
        login_page.enter_password(EXISTING_USER["password"])
        login_page.click_login_button()
        home_page = HomePage(driver, test_config)
        assert home_page.is_logged_in() is True

    def test_incorrect_login_existing_user(self, driver, test_config) -> None:
        login_page = LoginPage(driver, test_config)
        login_page.open()
        login_page.enter_email(EXISTING_USER["email"])
        login_page.enter_password("thisisawrongpassword!!!")
        login_page.click_login_button()
        assert login_page.check_login_error_message() is True, "Login error message is not displayed."

    def test_logout_user(self, driver, test_config) -> None:
        login_page = LoginPage(driver, test_config)
        login_page.open()
        login_page.enter_email(EXISTING_USER["email"])
        login_page.enter_password(EXISTING_USER["password"])
        login_page.click_login_button()
        homepage = HomePage(driver, test_config)
        homepage.is_logged_in(), "Login failed."

