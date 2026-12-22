"""Royal Bank of America | User profile tests

Place this file in testCases/ and run from the project root.

Run all three tests:
    pytest -v -s testCases/test_Bankapp_User_Profile_001.py --browser chrome

Generate an HTML report:
    pytest -v testCases/test_Bankapp_User_Profile_001.py.py --browser chrome --html=HTMLReports/my_report.html

Generate and view an Allure report:
    pytest -v testCases/test_Bankapp_User_Profile_001.py.py --browser chrome --alluredir=AllureReports
    allure serve AllureReports
"""
import time
import allure
import pytest
from faker import Faker

from Utilities.Logger import log_generator_class
from pageObjects.Login_Page import Login_Page_Class
from pageObjects.Create_User_Page import Registration_Page_Class
from Utilities.Read_Config import ReadConfigClass


@pytest.mark.usefixtures("browser_setup")
class Test_User_Profile:
    driver = None
    email = ReadConfigClass.get_data_for_email()
    password = ReadConfigClass.get_data_for_password()
    home_page_url = ReadConfigClass.get_home_url()
    create_user_url = ReadConfigClass.get_create_user_url()
    login_url = ReadConfigClass.get_login_url()
    log = log_generator_class.loggen_method()

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Verify Application Url")
    @allure.description("This test case is to validate Royal Bank of America title functionality ")
    @allure.link(home_page_url)
    @allure.story("Story 1")
    @allure.epic("Epic 1")
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_Bankapp_URL_001(self):
        self.log.info("STARTED - test_Bankapp_URL_001")
        self.log.info(f"Opening the home page at {self.home_page_url}")
        self.driver.get(self.home_page_url)
        self.log.info(f"Expected title 'Royal Bank of America'. Actual title {self.driver.title!r}.")

        if self.driver.title == "Royal Bank of America":
            self.log.info("The page title matches. Saving the home page screenshot.")
            self.driver.save_screenshot(".\\Screenshots\\CredKart_Home_Page_pass.png")
            allure.attach.file(".\\Screenshots\\CredKart_Home_Page_pass.png",
                               name="CredKart_Home_Page_pass", attachment_type=allure.attachment_type.PNG)
            self.log.info("PASSED - test_Bankapp_URL_001")
        else:
            self.log.error(f"Expected 'Royal Bank of America' but found {self.driver.title!r}.")
            self.log.info("Saving the home page failure screenshot.")
            self.driver.save_screenshot(".\\Screenshots\\CredKart_Home_Page_fail.png")
            allure.attach.file(".\\Screenshots\\CredKart_Home_Page_fail.png",
                               name="CredKart_Home_Page_fail", attachment_type=allure.attachment_type.PNG)
            self.log.error("FAILED - test_Bankapp_URL_001")
            assert False
        self.log.info("COMPLETED - test_Bankapp_URL_001")

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Verify User Login")
    @allure.description("This test case is to validate Royal Bank of America user login functionality ")
    @allure.link(login_url)
    @allure.story("Story 2")
    @allure.epic("Epic 1")
    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.user_profile
    def test_Bankapp_login_002(self):
        self.log.info("STARTED - test_Bankapp_login_002")
        self.log.info(f"Opening the login page at {self.login_url}")
        self.driver.get(self.login_url)
        self.lp = Login_Page_Class(self.driver)

        self.log.info("Entering the configured email address.")
        self.lp.enter_email(self.email)
        self.log.info("Entering the configured password.")
        self.lp.enter_password(self.password)
        self.log.info("Clicking the Login button.")
        self.lp.click_submit()

        self.log.info("Checking whether the user menu is visible after login.")
        if self.lp.verify_menu() == "Pass":
            self.log.info("The user menu is visible. Opening the menu.")
            self.lp.click_menu()
            self.log.info("Clicking Logout.")
            self.lp.click_logout()
            self.log.info("Saving the screenshot after clicking Logout.")
            self.driver.save_screenshot(".\\Screenshots\\User_Login_pass.png")
            allure.attach.file(".\\Screenshots\\User_Login_pass.png", name="User_Login_pass",
                               attachment_type=allure.attachment_type.PNG)
            self.log.info("PASSED - test_Bankapp_login_002")
        else:
            self.log.error("Login verification failed. verify_menu() did not return 'Pass'.")
            self.log.info("Saving the login failure screenshot.")
            self.driver.save_screenshot(".\\Screenshots\\User_Login_fail.png")
            self.log.error("FAILED - test_Bankapp_login_002")
            assert False
        self.log.info("COMPLETED - test_Bankapp_login_002")

    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Verify User Registration")
    @allure.description("This test case is to validate Royal Bank of America user registration functionality ")
    @allure.link(create_user_url)
    @allure.story("Story 2")
    @allure.epic("Epic 1")
    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.user_profile
    def test_Bankapp_Registration_003(self):
        self.log.info("STARTED - test_Bankapp_Registration_003")
        self.log.info(f"Opening the Create User page at {self.create_user_url}")
        self.driver.get(self.create_user_url)

        self.log.info("Generating a name, email address and phone number using Faker.")
        name_data = Faker().name()
        email_data = Faker().email()
        phone_data = Faker("en_IN").numerify("9#########")
        print(f"name_data-{name_data}-email_data-{email_data}-phone_data-{phone_data}")

        self.rp = Registration_Page_Class(self.driver)
        self.lp = Login_Page_Class(self.driver)

        self.log.info("Entering the generated name.")
        self.rp.enter_username(name_data)
        self.log.info("Entering the registration password.")
        self.rp.enter_password("Password@123")
        self.log.info("Entering the generated email address.")
        self.rp.enter_email(email_data)
        self.log.info("Entering the generated phone number.")
        self.rp.enter_phone(phone_data)
        self.log.info("Waiting 5 seconds before the Create User step.")

        self.rp.Click_Create_User()


        self.log.info("Checking whether the user was created successfully.")
        if self.rp.Verify_Create_User() == "pass":
            self.log.info("User creation verified. Saving the registration screenshot.")
            self.driver.save_screenshot(".\\Screenshots\\User_registration_pass.png")
            allure.attach.file(".\\Screenshots\\User_registration_pass.png", name="User_registration_pass",
                               attachment_type=allure.attachment_type.PNG)
            self.log.info("PASSED - test_Bankapp_Registration_003")
        else:
            self.log.error("Registration verification failed. Verify_Create_User() did not return 'pass'.")
            self.log.info("Saving the registration failure screenshot.")
            self.driver.save_screenshot(".\\Screenshots\\User_registration_fail.png")
            self.log.error("FAILED - test_Bankapp_Registration_003")
            assert False
        self.log.info("COMPLETED - test_Bankapp_Registration_003")
