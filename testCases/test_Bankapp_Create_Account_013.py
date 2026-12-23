
"""
FR-013: Create Account Test

Run:
python -m pytest testCases/test_Bankapp_Create_Account_013.py -v -s
"""

import allure
import pytest
import time
from Utilities.Logger import log_generator_class
from Utilities.Read_Config import ReadConfigClass
from pageObjects.Login_Page import Login_Page_Class
from pageObjects.Create_Account_Page import Create_Account_Page_Class


@pytest.mark.usefixtures("browser_setup")
class Test_Create_Account:

    driver = None

    # Configuration
    create_account_url = ReadConfigClass.get_create_account_url()
    login_url = ReadConfigClass.get_login_url()
    email = ReadConfigClass.get_data_for_email()
    password = ReadConfigClass.get_data_for_password()

    log = log_generator_class.loggen_method()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("FR-013 - Verify customer can create a Saving Account")
    @allure.description(
        "Verify that an existing customer can create a Saving Account."
    )
    @allure.link(create_account_url)
    @allure.epic("Royal Bank of America")
    @allure.feature("Account Management")
    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.create_account
    def test_Bankapp_Create_Account_013(self):

        self.log.info("STARTED - test_Bankapp_Create_Account_013")

        # Step 1: Open Login page
        self.log.info("Opening Login page")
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

        # Step 4: Open Create Account page
        self.driver.get(self.create_account_url)

        self.ap = Create_Account_Page_Class(self.driver)

        # Step 5: Enter Customer ID
        self.ap.enter_customer_id("1033")

        # Step 6: Select Saving Account
        self.ap.select_account_type("1")

        # Step 7: Enter Balance
        self.ap.enter_balance("500000")

        # Step 8: Click Create Account
        self.ap.click_create_account()

        # Step 9: Wait for the final account creation response
        confirmation = ""

        for attempt in range(30):
            confirmation = self.ap.get_success_message()

            print("Application Result:", confirmation)

            if "success" in confirmation.lower():
                break

            if "error" in confirmation.lower():
                break

            time.sleep(5)

        # Step 10: Verify success message only
        assert "success" in confirmation.lower(), (
            f"Account creation failed or timed out. Actual message: {confirmation}"
        )

        self.log.info("Account created successfully: %s", confirmation)

        # Step 10: Save screenshot
        self.driver.save_screenshot(
            ".\\Screenshots\\Create_Account_FR013_pass.png"
        )

        allure.attach.file(
            ".\\Screenshots\\Create_Account_FR013_pass.png",
            name="Create_Account_FR013_pass",
            attachment_type=allure.attachment_type.PNG
        )

        # Step 11: Attach success message to Allure report
        allure.attach(
            f"Success message: {confirmation}",
            name="Create Account Result",
            attachment_type=allure.attachment_type.TEXT
        )

        self.log.info("PASSED - test_Bankapp_Create_Account_013")
