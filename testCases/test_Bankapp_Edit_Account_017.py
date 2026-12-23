import pytest
import allure

from pageObjects.Login_Page import Login_Page_Class
from pageObjects.Edit_Account_Page import Edit_Account_Page_Class
from Utilities.Read_Config import ReadConfigClass
from Utilities.Logger import log_generator_class


@pytest.mark.edit_account
class Test_Edit_Account_017:

    login_url = ReadConfigClass.get_login_url()
    edit_account_url = ReadConfigClass.get_edit_account_url()

    email = ReadConfigClass.get_data_for_email()
    password = ReadConfigClass.get_data_for_password()

    log = log_generator_class.loggen_method()

    @allure.title("FR-017 - Verify Edit Account")
    def test_edit_account_017(self, browser_setup):

        self.driver = browser_setup

        # Login
        self.driver.get(self.login_url)

        self.lp = Login_Page_Class(self.driver)

        self.lp.enter_email(self.email)
        self.lp.enter_password(self.password)
        self.lp.click_submit()

        assert self.lp.verify_menu() == "Pass", "Login failed"

        self.log.info("Login successful")

        # Open Edit Account page
        self.driver.get(self.edit_account_url)

        print("Current URL:", self.driver.current_url)
        print("Page Title:", self.driver.title)

        self.driver.save_screenshot(
            "Screenshots/Edit_Account_Debug.png"
        )

        print("Page Source:")
        print(self.driver.page_source[:5000])

        self.ap = Edit_Account_Page_Class(self.driver)

        # Search Account ID
        # self.ap.enter_account_id("21")
        # self.ap.click_search()

        # Verify existing account details
        assert self.ap.verify_customer_id("21"), \
            "Customer ID is incorrect"

        assert self.ap.verify_account_type("Current Account"), \
            "Account type is incorrect"

        # Update balance
        self.ap.update_balance("500000")
        self.ap.click_update_account()

        # Verify success message
        actual_message = self.ap.get_success_message()

        assert "account updated successfully" in actual_message.lower(), \
            f"Account update failed. Actual message: {actual_message}"

        self.log.info("Account updated successfully")

        self.driver.save_screenshot(
            ".\\Screenshots\\Edit_Account_FR017_pass.png"
        )

        allure.attach(
            self.driver.get_screenshot_as_png(),
            name="Edit Account Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

        allure.attach(
            actual_message,
            name="Success Message",
            attachment_type=allure.attachment_type.TEXT
        )