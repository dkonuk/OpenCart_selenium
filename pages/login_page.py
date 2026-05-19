from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.signup_form_page import SignupFormPage
from fixtures.test_users import EXISTING_USER

class LoginPage(BasePage):

    # LOCATORS
    _NEW_USER_SIGNUP_TEXT = (By.XPATH, "//h2[text()='New User Signup!']")

    #NEW USER
    _USERNAME_TEXT = (By.CSS_SELECTOR, "[data-qa='signup-name']")
    _NEW_USER_EMAIL = (By.CSS_SELECTOR, "[data-qa='signup-email']")
    _SIGNUP_BUTTON = (By.CSS_SELECTOR, "[data-qa='signup-button']")
    _SIGNUP_ERROR_MESSAGE = (By.XPATH, "//p[text()='Email Address already exist!']")

    # EXISTING USER
    _USER_EMAIL = (By.CSS_SELECTOR, "[data-qa='login-email']")
    _USER_PASSWORD = (By.CSS_SELECTOR, "[data-qa='login-password']")
    _LOGIN_BUTTON = (By.CSS_SELECTOR, "[data-qa='login-button']")
    _LOGIN_ERROR_MESSAGE = (By.XPATH, "//p[text()='Your email or password is incorrect!']")

    def open(self, path: str = "") -> 'BasePage':
        super().open("/login")
        return self

    def is_new_user_signup_visible(self) -> bool:
        return self.is_element_visible(self._NEW_USER_SIGNUP_TEXT)

    # Login Form (Existing User)

    def enter_email(self, email: str) -> 'BasePage':
        self.enter_text(self._USER_EMAIL, email)
        return self

    def enter_password(self, password: str) -> 'BasePage':
        self.enter_text(self._USER_PASSWORD, password)
        return self

    def click_login_button(self) -> 'BasePage':
        self.click(self._LOGIN_BUTTON)
        return self

    def check_login_error_message(self) -> bool:
        return self.is_element_visible(self._LOGIN_ERROR_MESSAGE)

    # Signup Form (New User)

    def enter_username(self, username: str) -> 'BasePage':
        self.enter_text(self._USERNAME_TEXT, username)
        return self

    def enter_email_address(self, email: str) -> 'BasePage':
        self.enter_text(self._NEW_USER_EMAIL, email)
        return self

    def click_signup_button(self) -> 'SignupFormPage':
        self.click(self._SIGNUP_BUTTON)
        self.wait_for_page_load()
        return SignupFormPage(self.driver, self.config)

    def is_signup_error_is_visible(self) -> bool :
        return self.is_element_visible(self._SIGNUP_ERROR_MESSAGE)




