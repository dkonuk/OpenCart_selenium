from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from helpers.factories import UserFactory
from pages import login_page

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.signup_form_page import SignupFormPage
from fixtures.test_users import EXISTING_USER
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pages.login_page import LoginPage
    from pages.signup_form_page import SignupFormPage

class TestRegisterUser:

    def test_register_user(self, driver, test_config) -> None:
        user = UserFactory.create()
        homepage = HomePage(driver, test_config)
        homepage.open()
        assert homepage.is_loaded(), "Homepage did not load correctly"
        login_page = homepage.click_signup_login_button()
        assert login_page.is_new_user_signup_visible()
        login_page.enter_username(user["name"])
        login_page.enter_email_address(user["email"])
        sign_up_form_page = login_page.click_signup_button()
        assert sign_up_form_page.is_enter_account_information_visible(), "Account information form is not visible."
        assert sign_up_form_page.get_name_value() == user["name"], "Pre-filled name does not match expected user data."
        assert sign_up_form_page.get_email_value() == user[
            "email"], "Pre-filled email does not match expected user data."

        # 2. Select Title (Conditional based on user data)
        if user["title"] == "Mr":
            sign_up_form_page.select_title_mr()
        elif user["title"] == "Mrs":
            sign_up_form_page.select_title_mrs()

        # 3. Fill Account Information & Preferences (using method chaining)
        (sign_up_form_page
         .enter_password(user["password"])
         .select_birth_day(user["date_of_birth"]["day"])
         .select_birth_month(user["date_of_birth"]["month"])
         .select_birth_year(user["date_of_birth"]["year"])
         .check_newsletter()
         .check_special_offers())

        # 4. Fill Address Information (using method chaining)
        (sign_up_form_page
         .enter_first_name(user["first_name"])
         .enter_last_name(user["last_name"])
         .enter_company(user["company"])
         .enter_address(user["address"])
         .enter_address2(user["address2"])
         .select_country(user["country"])
         .enter_state(user["state"])
         .enter_city(user["city"])
         .enter_zipcode(user["zipcode"])
         .enter_mobile_number(user["mobile_number"]))

        # 5. Submit the form and capture the next page object
        account_created_page = sign_up_form_page.click_create_account()
        account_created_page.dismiss_google_vignette()


        # 6. Final assertion to ensure the transition occurred successfully
        assert account_created_page is not None, "Failed to navigate to the Account Created page."
        assert account_created_page.is_account_created_visible(), "Account Created page is not visible."
        logged_in_homepage = account_created_page.click_continue_button()

        assert logged_in_homepage.is_loaded(), "Homepage did not load correctly after account creation."
        assert logged_in_homepage.is_logged_in(), "User is not logged in after account creation."
        account_delete_page =  logged_in_homepage.click_delete_account_button()
        account_delete_page.is_account_deleted_visible(), "Account Deleted page is not visible."
        homepage_after_account_deleted = account_delete_page.click_continue_button()
        homepage_after_account_deleted.is_loaded(), "Homepage did not load correctly after account deletion."
        homepage_after_account_deleted.is_not_logged_in(), "User is still logged in after account deletion."

    def test_register_user_with_existing_email(self, driver, test_config) -> None:
        user = UserFactory.create()
        homepage = HomePage(driver, test_config)
        homepage.open()
        assert homepage.is_loaded(), "Homepage did not load correctly"
        login_page = homepage.click_signup_login_button()
        assert login_page.is_new_user_signup_visible()
        login_page.enter_username(user["name"])
        login_page.enter_email_address(EXISTING_USER["email"])
        login_page.click_signup_button()
        login_page.is_signup_error_is_visible(), "Signup error message is not displayed."