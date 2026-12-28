
import random

from pageObjects.Login_Page import Login_Page
from pageObjects.Create_Customer_Page import Create_Customer_Page
from Utilities.Read_Config import Read_Config


class Test_Create_Customer:

    username = Read_Config.get_username()
    password = Read_Config.get_password()

    def test_create_customer(self, driver):

        login = Login_Page(driver)

        login.enter_username(self.username)
        login.enter_password(self.password)
        login.click_login()

    
        customer = Create_Customer_Page(driver)

        userId = str(random.randint(10000000, 99999999))

        customer.create_customer(
            userId,
            "Rahul",
            "Sharma",
            "1995-05-15",
            "MG Road, Pune",
            "Pune",
            "Maharashtra",
            "41101"
        )

        success = customer.get_success_message()

        assert success != "", \
            "Customer creation success message was not displayed"

        print("Customer created successfully!")
        print("Customer ID:", userId)
        print("Success Message:", success)
