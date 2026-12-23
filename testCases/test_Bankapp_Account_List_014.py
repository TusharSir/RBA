
"""
FR-014: Account List Test

Run:
python -m pytest testCases/test_Bankapp_Account_List_014.py -v -s
"""

import allure
import pytest

from Utilities.Logger import log_generator_class
from Utilities.Read_Config import ReadConfigClass

from pageObjects.Login_Page import Login_Page_Class
from pageObjects.Account_List_Page import Account_List_Page_Class


@pytest.mark.usefixtures("browser_setup")
class Test_Account_List:

    driver = None

    login_url = ReadConfigClass.get_login_url()
    email = ReadConfigClass.get_data_for_email()
    password = ReadConfigClass.get_data_for_password()

    # Add this method to Read_Config.py and its URL to config.ini
    account_list_url = ReadConfigClass.get_view_accounts_url()

    log = log_generator_class.loggen_method()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("FR-014 - Verify Account List")
    @allure.description(
        "Verify account ID, customer ID, account type and balance."
    )
    @allure.epic("Royal Bank of America")
    @allure.feature("Account Management")
    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.account_list
    def test_Bankapp_Account_List_014(self):

        self.log.info("STARTED - test_Bankapp_Account_List_014")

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

        # Step 4: Open Account List page
        self.driver.get(self.account_list_url)

        self.ap = Account_List_Page_Class(self.driver)

        # Step 5: Get account list
        account_rows = self.ap.get_account_list()

        print("\nAccount List:")
        for row in account_rows:
            print(row)

        assert account_rows, "No accounts are displayed."

        # Step 6: Verify account 301
        assert self.ap.verify_account_details(
            "128", "105", "Saving Account", "1"
        ), "Account 128 details were not found."

        self.log.info("Account 301 details verified.")

        # Step 7: Verify account 302
        assert self.ap.verify_account_details(
            "143", "121", "Current Account", "1500"
        ), "Account 302 details were not found."

        self.log.info("Account 321 details verified.")

        # Step 8: Save screenshot
        self.driver.save_screenshot(
            ".\\Screenshots\\Account_List_FR014_pass.png"
        )

        allure.attach.file(
            ".\\Screenshots\\Account_List_FR014_pass.png",
            name="Account_List_FR014_pass",
            attachment_type=allure.attachment_type.PNG
        )

        # Step 9: Attach account list to Allure
        allure.attach(
            "\n".join(account_rows),
            name="Account List Details",
            attachment_type=allure.attachment_type.TEXT
        )

        self.log.info("PASSED - test_Bankapp_Account_List_014")
