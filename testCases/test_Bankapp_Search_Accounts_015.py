
"""
FR-015: Search Accounts Test

Run:
python -m pytest testCases/test_Bankapp_Search_Accounts_015.py -v -s
"""

import allure
import pytest

from Utilities.Logger import log_generator_class
from Utilities.Read_Config import ReadConfigClass

from pageObjects.Login_Page import Login_Page_Class
from pageObjects.Search_Accounts_Page import Search_Accounts_Page_Class


@pytest.mark.usefixtures("browser_setup")
class Test_Search_Accounts:

    driver = None

    login_url = ReadConfigClass.get_login_url()
    email = ReadConfigClass.get_data_for_email()
    password = ReadConfigClass.get_data_for_password()

    # Use your actual Search Accounts URL
    search_accounts_url = ReadConfigClass.get_search_accounts_url()

    log = log_generator_class.loggen_method()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("FR-015 - Verify Search Account using Account ID")
    @allure.description(
        "Verify that the user can search an account using Account ID 301."
    )
    @allure.epic("Royal Bank of America")
    @allure.feature("Account Management")
    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.search_accounts
    def test_Bankapp_Search_Accounts_015(self):

        self.log.info("STARTED - test_Bankapp_Search_Accounts_015")

        # Step 1: Open Login page
        self.driver.get(self.login_url)

        # Step 2: Login
        self.lp = Login_Page_Class(self.driver)

        self.lp.enter_email(self.email)
        self.lp.enter_password(self.password)
        self.lp.click_submit()

        # Step 3: Verify login
        assert self.lp.verify_menu() == "Pass", (
            "Login failed. User menu is not visible."
        )

        self.log.info("Login successful")

        # Step 4: Open Search Accounts page
        self.driver.get(self.search_accounts_url)

        self.ap = Search_Accounts_Page_Class(self.driver)

        # Step 5: Enter Account ID
        self.ap.enter_account_id("301")

        # Step 6: Click Search Account
        self.ap.click_search_account()

        # Step 7: Verify search result
        result = self.ap.get_search_result()

        print("Search Account Result:", result)

        assert result, "No account details were displayed."

        assert "301" in result, (
            f"Expected Account ID 301, but actual result was: {result}"
        )

        self.log.info("Account search successful: %s", result)

        # Step 8: Save screenshot
        self.driver.save_screenshot(
            ".\\Screenshots\\Search_Accounts_FR015_pass.png"
        )

        allure.attach.file(
            ".\\Screenshots\\Search_Accounts_FR015_pass.png",
            name="Search_Accounts_FR015_pass",
            attachment_type=allure.attachment_type.PNG
        )

        allure.attach(
            f"Search Result: {result}",
            name="Search Account Result",
            attachment_type=allure.attachment_type.TEXT
        )

        self.log.info("PASSED - test_Bankapp_Search_Accounts_015")
