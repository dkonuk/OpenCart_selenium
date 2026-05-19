"""
test_users.py - Predefined Test Users
=======================================
Provides credentials for pre-existing registered accounts on automationexercise.com.

Used by tests that require a logged-in user without going through registration:
- TC2:  Login with correct email and password
- TC4:  Logout user
- TC16: Place order: Login before checkout

Design Decisions:
-----------------
1. Fail immediately on missing variables: if credentials are not set, every
   auth test will fail anyway. Raising EnvironmentError at import time surfaces
   the problem early with a clear, actionable message instead of a confusing
   NoneType error deep inside a test.

2. No factory pattern: this file does not generate data. It reads and exposes
   static credentials. A simple dict is the right tool here.

3. Three variables required: email and password are obvious. Name is also needed
   because several tests verify the "Logged in as username" text in the navbar,
   which requires knowing what name the account was registered with.

4. os.getenv() over python-dotenv directly: reading from os.environ works
   identically in local (via .env + python-dotenv loaded in conftest) and
   CI/CD environments (where variables are injected directly). This file
   stays environment-agnostic.

Setup:
------
    1. Create a .env file in your project root (never commit this file)
    2. Add the following variables:

        TEST_USER_EMAIL=your_registered_email@example.com
        TEST_USER_PASSWORD=your_password
        TEST_USER_NAME=Your Registered Name

    3. Ensure python-dotenv is installed:
        pip install python-dotenv

    4. Ensure conftest.py loads the .env file at session start:
        from dotenv import load_dotenv
        load_dotenv()

Usage:
------
    from fixtures.test_users import EXISTING_USER

    login_page.enter_email(EXISTING_USER["email"])
    login_page.enter_password(EXISTING_USER["password"])

    assert navbar.get_logged_in_username() == EXISTING_USER["name"]
"""

import os


def _get_env_variable(variable_name: str) -> str:
    """
    Reads an environment variable and raises immediately if it is missing.

    Raises:
        EnvironmentError: If the variable is not set, with a clear message
                          telling the developer exactly what is missing and
                          where to set it.
    """
    value = os.getenv(variable_name)

    if value is None:
        raise EnvironmentError(
            f"\n\n"
            f"  Missing environment variable: '{variable_name}'\n"
            f"  ------------------------------------------------\n"
            f"  This variable is required to run authentication tests.\n\n"
            f"  To fix this:\n"
            f"  1. Create a '.env' file in your project root if it does not exist\n"
            f"  2. Add the following line to your '.env' file:\n\n"
            f"         {variable_name}=your_value_here\n\n"
            f"  3. Make sure '.env' is listed in your '.gitignore' file\n"
            f"  4. See '.env.example' for all required variables\n"
        )

    return value


# --- Existing User Credentials ---
# Loaded once at import time. If any variable is missing, EnvironmentError
# is raised immediately before any test has a chance to run.

EXISTING_USER: dict = {
    "email": _get_env_variable("TEST_USER_EMAIL"),
    "password": _get_env_variable("TEST_USER_PASSWORD"),
    "name": _get_env_variable("TEST_USER_NAME"),
}