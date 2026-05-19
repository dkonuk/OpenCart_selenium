from selenium.webdriver.common.by import By

from pages.account_created_page import AccountCreatedPage
from pages.base_page import BasePage
from selenium.webdriver.support.ui import Select
import logging


logger = logging.getLogger(__name__)


class SignupFormPage(BasePage):
    #LOCATORS

    # Title radio buttons
    _TITLE_MR = (By.CSS_SELECTOR, "input#id_gender1")
    _TITLE_MRS = (By.CSS_SELECTOR, "input#id_gender2")

    # Pre-populated fields (value lives in HTML 'value' attribute, not text)
    _NAME_INPUT = (By.CSS_SELECTOR, "input[data-qa='name']")
    _EMAIL_INPUT = (By.CSS_SELECTOR, "input[data-qa='email']")
    @staticmethod
    def _title_radio(title: str) -> tuple:
        """Build locator for a title radio button using the factory value."""
        return (By.CSS_SELECTOR, f"input[name='title'][value='{title}']")

    _ENTER_ACCOUNT_INFO_HEADING = (By.XPATH,"//b[text()='Enter Account Information']",)
    _NAME = (By.CSS_SELECTOR, "[data-qa='name']")
    _EMAIL = (By.CSS_SELECTOR, "[data-qa='email']")
    _PASSWORD = (By.CSS_SELECTOR, "[data-qa='password']")
    _DATE_OF_BIRTH_DAY = (By.CSS_SELECTOR, "[data-qa='days']")
    _DATE_OF_BIRTH_MONTH = (By.CSS_SELECTOR, "[data-qa='months']")
    _DATE_OF_BIRTH_YEAR = (By.CSS_SELECTOR, "[data-qa='years']")
    _NEWSLETTER_CHECKBOX = (By.CSS_SELECTOR, "input#newsletter")
    _SPECIAL_OFFERS_CHECKBOX = (By.CSS_SELECTOR, "input#optin")
    _FIRST_NAME_INPUT = (By.CSS_SELECTOR, "[data-qa='first_name']")
    _LAST_NAME_INPUT = (By.CSS_SELECTOR, "[data-qa='last_name']")
    _COMPANY_INPUT = (By.CSS_SELECTOR, "[data-qa='company']")
    _ADDRESS_INPUT = (By.CSS_SELECTOR, "[data-qa='address']")
    _ADDRESS2_INPUT = (By.CSS_SELECTOR, "[data-qa='address2']")
    _COUNTRY_SELECT = (By.CSS_SELECTOR, "[data-qa='country']")
    _STATE_INPUT = (By.CSS_SELECTOR, "[data-qa='state']")
    _CITY_INPUT = (By.CSS_SELECTOR, "[data-qa='city']")
    _ZIPCODE_INPUT = (By.CSS_SELECTOR, "[data-qa='zipcode']")
    _MOBILE_NUMBER_INPUT = (By.CSS_SELECTOR, "[data-qa='mobile_number']")
    _CREATE_ACCOUNT_BUTTON = (By.CSS_SELECTOR, "[data-qa='create-account']")

    # Page Verification

    def is_enter_account_information_visible(self) -> bool:
        return self.is_element_visible(self._ENTER_ACCOUNT_INFO_HEADING)

    def get_name_value(self) -> str:
        return self.get_attribute(self._NAME_INPUT, "value")

    def get_email_value(self) -> str:
        return self.get_attribute(self._EMAIL_INPUT, "value")

    def select_title_mr(self) -> "SignupFormPage":
        self.click(self._TITLE_MR)
        return self

    def select_title_mrs(self) -> "SignupFormPage":
        self.click(self._TITLE_MRS)
        return self

    def enter_password(self, password: str) -> "SignupFormPage":
        logger.debug("Entering password")
        self.enter_text(self._PASSWORD, password)
        return self

    def select_birth_day(self, day: str | int) -> "SignupFormPage":
        """Select the birth day from the 'Days' dropdown.

        Args:
            day: Day as a string (e.g. "15") or integer (e.g. 15).
                 Must match an <option> value in the dropdown exactly.

        Returns:
            SignupPage: self, for method chaining.
        """
        str_day = str(day)
        logger.debug("Selecting birth day: %s", str_day)
        element = self.find_element(self._DATE_OF_BIRTH_DAY)
        Select(element).select_by_value(str_day)
        return self

    def select_birth_month(self, month: str | int) -> "SignupFormPage":
        """Select the birth month from the 'Months' dropdown.

        Args:
            month: Month as a string (e.g. "6") or integer (e.g. 6).
                   Must match an <option> value in the dropdown (1–12).

        Returns:
            SignupPage: self, for method chaining.
        """
        str_month = str(month)
        logger.debug("Selecting birth month: %s", str_month)
        element = self.find_element(self._DATE_OF_BIRTH_MONTH)
        Select(element).select_by_value(str_month)
        return self

    def select_birth_year(self, year: str | int) -> "SignupFormPage":
        """Select the birth year from the 'Years' dropdown.

        Args:
            year: Year as a string (e.g. "1990") or integer (e.g. 1990).
                  Must match an <option> value in the dropdown exactly.

        Returns:
            SignupPage: self, for method chaining.
        """
        str_year = str(year)
        logger.debug("Selecting birth year: %s", str_year)
        element = self.find_element(self._DATE_OF_BIRTH_YEAR)
        Select(element).select_by_value(str_year)
        return self

    # ------------------------------------------------------------------ #
    # Preference checkboxes                                               #
    # ------------------------------------------------------------------ #

    def check_newsletter(self) -> "SignupFormPage":
        """Check the 'Sign up for our newsletter!' checkbox.

        Idempotent — only clicks if the checkbox is not already checked.

        Returns:
            SignupPage: self, for method chaining.
        """
        logger.debug("Checking newsletter checkbox")
        element = self.find_element(self._NEWSLETTER_CHECKBOX)
        if not element.is_selected():
            self.click(self._NEWSLETTER_CHECKBOX)
        return self

    def uncheck_newsletter(self) -> "SignupFormPage":
        """Uncheck the 'Sign up for our newsletter!' checkbox.

        Idempotent — only clicks if the checkbox is currently checked.

        Returns:
            SignupPage: self, for method chaining.
        """
        logger.debug("Unchecking newsletter checkbox")
        element = self.find_element(self._NEWSLETTER_CHECKBOX)
        if element.is_selected():
            self.click(self._NEWSLETTER_CHECKBOX)
        return self

    def is_newsletter_checked(self) -> bool:
        """Return whether the newsletter checkbox is currently checked.

        Returns:
            bool: True if checked, False otherwise.
        """
        return self.find_element(self._NEWSLETTER_CHECKBOX).is_selected()

    def check_special_offers(self) -> "SignupFormPage":
        """Check the 'Receive special offers from our partners!' checkbox.

        Idempotent — only clicks if the checkbox is not already checked.

        Returns:
            SignupPage: self, for method chaining.
        """
        logger.debug("Checking special offers checkbox")
        element = self.find_element(self._SPECIAL_OFFERS_CHECKBOX)
        if not element.is_selected():
            self.click(self._SPECIAL_OFFERS_CHECKBOX)
        return self

    def uncheck_special_offers(self) -> "SignupFormPage":
        """Uncheck the 'Receive special offers from our partners!' checkbox.

        Idempotent — only clicks if the checkbox is currently checked.

        Returns:
            SignupPage: self, for method chaining.
        """
        logger.debug("Unchecking special offers checkbox")
        element = self.find_element(self._SPECIAL_OFFERS_CHECKBOX)
        if element.is_selected():
            self.click(self._SPECIAL_OFFERS_CHECKBOX)
        return self

    def is_special_offers_checked(self) -> bool:
        """Return whether the special offers checkbox is currently checked.

        Returns:
            bool: True if checked, False otherwise.
        """
        return self.find_element(self._SPECIAL_OFFERS_CHECKBOX).is_selected()

    # ------------------------------------------------------------------ #
    # Address Information section                                         #
    # ------------------------------------------------------------------ #

    def enter_first_name(self, first_name: str) -> "SignupFormPage":
        """Enter the first name into the address section.

        Args:
            first_name: First name string.

        Returns:
            SignupPage: self, for method chaining.
        """
        logger.debug("Entering first name: %s", first_name)
        self.enter_text(self._FIRST_NAME_INPUT, first_name)
        return self

    def enter_last_name(self, last_name: str) -> "SignupFormPage":
        """Enter the last name into the address section.

        Args:
            last_name: Last name string.

        Returns:
            SignupPage: self, for method chaining.
        """
        logger.debug("Entering last name: %s", last_name)
        self.enter_text(self._LAST_NAME_INPUT, last_name)
        return self

    def enter_company(self, company: str) -> "SignupFormPage":
        """Enter the company name (optional field).

        Args:
            company: Company name string.

        Returns:
            SignupPage: self, for method chaining.
        """
        logger.debug("Entering company: %s", company)
        self.enter_text(self._COMPANY_INPUT, company)
        return self

    def enter_address(self, address: str) -> "SignupFormPage":
        """Enter the primary address (Address 1).

        Args:
            address: Street address string.

        Returns:
            SignupPage: self, for method chaining.
        """
        logger.debug("Entering address: %s", address)
        self.enter_text(self._ADDRESS_INPUT, address)
        return self

    def enter_address2(self, address2: str) -> "SignupFormPage":
        """Enter the secondary address (Address 2 / apartment, suite, etc.).

        Args:
            address2: Secondary address string.

        Returns:
            SignupPage: self, for method chaining.
        """
        logger.debug("Entering address2: %s", address2)
        self.enter_text(self._ADDRESS2_INPUT, address2)
        return self

    def select_country(self, country: str) -> "SignupFormPage":
        """Select a country from the Country dropdown by visible text.

        Args:
            country: Visible option label (e.g. "United States", "Canada",
                     "Australia", "India", "United Kingdom", "Singapore",
                     "New Zealand").

        Returns:
            SignupPage: self, for method chaining.
        """
        logger.debug("Selecting country: %s", country)
        element = self.find_element(self._COUNTRY_SELECT)
        Select(element).select_by_visible_text(country)
        return self

    def enter_state(self, state: str) -> "SignupFormPage":
        """Enter the state / province.

        Args:
            state: State name string.

        Returns:
            SignupPage: self, for method chaining.
        """
        logger.debug("Entering state: %s", state)
        self.enter_text(self._STATE_INPUT, state)
        return self

    def enter_city(self, city: str) -> "SignupFormPage":
        """Enter the city.

        Args:
            city: City name string.

        Returns:
            SignupPage: self, for method chaining.
        """
        logger.debug("Entering city: %s", city)
        self.enter_text(self._CITY_INPUT, city)
        return self

    def enter_zipcode(self, zipcode: str) -> "SignupFormPage":
        """Enter the ZIP / postal code.

        Args:
            zipcode: Zip code string.

        Returns:
            SignupPage: self, for method chaining.
        """
        logger.debug("Entering zipcode: %s", zipcode)
        self.enter_text(self._ZIPCODE_INPUT, zipcode)
        return self

    def enter_mobile_number(self, mobile_number: str) -> "SignupFormPage":
        """Enter the mobile / phone number.

        Args:
            mobile_number: Phone number string.

        Returns:
            SignupPage: self, for method chaining.
        """
        logger.debug("Entering mobile number: %s", mobile_number)
        self.enter_text(self._MOBILE_NUMBER_INPUT, mobile_number)
        return self

    # ------------------------------------------------------------------ #
    # CTA — exits SignupPage                                              #
    # ------------------------------------------------------------------ #

    def click_create_account(self) -> "AccountCreatedPage":
        """Click the 'Create Account' button and return AccountCreatedPage.

        Waits for the URL to contain '/account_created' before returning
        the next page object.

        Returns:
            AccountCreatedPage: Page object for the account confirmation page.
        """
        # Lazy import prevents circular-import errors at module load time
        from pages.account_created_page import AccountCreatedPage  # noqa: PLC0415

        logger.info("Clicking 'Create Account' button")
        self.click(self._CREATE_ACCOUNT_BUTTON)
        self.wait_for_url_contains("account_created")
        page = AccountCreatedPage(self.driver, self.config)
        if not page.is_account_created_visible():
            raise AssertionError(
                f"Expected AccountCreatedPage. Current URL: {self.driver.current_url}"
            )
        return page

    # ------------------------------------------------------------------ #
    # High-level composite methods                                        #
    # ------------------------------------------------------------------ #

    def fill_account_information(
            self,
            *,
            title: str,
            password: str,
            birth_day: str | int,
            birth_month: str | int,
            birth_year: str | int,
            newsletter: bool = False,
            special_offers: bool = False,
    ) -> "SignupFormPage":
        """Fill the 'Enter Account Information' section in one call.

        Name and email are already pre-populated by the site from the
        previous step — this method covers everything else in that section.

        Args:
            title:          "Mr" or "Mrs" (case-insensitive).
            password:       Account password.
            birth_day:      Day value for the DOB day dropdown (e.g. "15").
            birth_month:    Month value for the DOB month dropdown (e.g. "6").
            birth_year:     Year value for the DOB year dropdown (e.g. "1990").
            newsletter:     If True, check the newsletter checkbox.
            special_offers: If True, check the special offers checkbox.

        Returns:
            SignupPage: self, for method chaining.

        Raises:
            ValueError: If title is not "mr" or "mrs" (case-insensitive).
        """
        logger.info("Filling account information section")

        title_lower = title.lower().strip()
        if title_lower == "mr":
            self.select_title_mr()
        elif title_lower == "mrs":
            self.select_title_mrs()
        else:
            raise ValueError(
                f"Invalid title '{title}'. Expected 'Mr' or 'Mrs'."
            )

        self.enter_password(password)
        self.select_birth_day(birth_day)
        self.select_birth_month(birth_month)
        self.select_birth_year(birth_year)

        if newsletter:
            self.check_newsletter()
        if special_offers:
            self.check_special_offers()

        return self

    def fill_address_information(
            self,
            *,
            first_name: str,
            last_name: str,
            company: str = "",
            address: str,
            address2: str = "",
            country: str,
            state: str,
            city: str,
            zipcode: str,
            mobile_number: str,
    ) -> "SignupFormPage":
        """Fill the 'Address Information' section in one call.

        Args:
            first_name:    First name.
            last_name:     Last name.
            company:       Company name (optional — leave blank to skip).
            address:       Primary street address.
            address2:      Secondary address (optional — leave blank to skip).
            country:       Country visible text (e.g. "United States").
            state:         State / province.
            city:          City.
            zipcode:       ZIP / postal code.
            mobile_number: Mobile phone number.

        Returns:
            SignupPage: self, for method chaining.
        """
        logger.info("Filling address information section")

        self.enter_first_name(first_name)
        self.enter_last_name(last_name)

        if company:
            self.enter_company(company)

        self.enter_address(address)

        if address2:
            self.enter_address2(address2)

        self.select_country(country)
        self.enter_state(state)
        self.enter_city(city)
        self.enter_zipcode(zipcode)
        self.enter_mobile_number(mobile_number)

        return self

    def register(self, user: dict) -> "AccountCreatedPage":
        """Complete the entire registration form and submit it.

        High-level convenience method for tests where registration is a
        *precondition* (TC14, TC15, TC23) rather than the subject under test.
        For TC1 (registration IS the test), use the granular methods so you
        can assert each field individually.

        Expected ``user`` dict keys (all provided by ``UserFactory.create()``):
            title, password, birth_day, birth_month, birth_year,
            newsletter, special_offers,
            first_name, last_name, company, address, address2,
            country, state, city, zipcode, mobile_number

        Args:
            user: Dictionary produced by ``UserFactory.create()``.

        Returns:
            AccountCreatedPage: Page object for the confirmation page.
        """
        logger.info("Completing full registration form for user: %s", user.get("email", ""))

        (
            self
            .fill_account_information(
                title=user["title"],
                password=user["password"],
                birth_day=user["birth_day"],
                birth_month=user["birth_month"],
                birth_year=user["birth_year"],
                newsletter=user.get("newsletter", False),
                special_offers=user.get("special_offers", False),
            )
            .fill_address_information(
                first_name=user["first_name"],
                last_name=user["last_name"],
                company=user.get("company", ""),
                address=user["address"],
                address2=user.get("address2", ""),
                country=user["country"],
                state=user["state"],
                city=user["city"],
                zipcode=user["zipcode"],
                mobile_number=user["mobile_number"],
            )
        )

        return self.click_create_account()


