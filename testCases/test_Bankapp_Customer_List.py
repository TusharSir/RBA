
import pytest

from pageObjects.Login_Page import Login_Page
from pageObjects.Customer_List_Page import Customer_List_Page
from Utilities.Read_Config import Read_Config


class Test_Bankapp_Customer_List:

    username = Read_Config.get_username()
    password = Read_Config.get_password()


    def login_to_application(self, driver):

        login = Login_Page(driver)

        login.enter_username(self.username)
        login.enter_password(self.password)
        login.click_login()

    
    def test_customer_list_page(self, driver):

        self.login_to_application(driver)

        customer = Customer_List_Page(driver)

        customer.click_customer_management()

        assert customer.is_customer_list_displayed(), \
            "Customer List page is not displayed"

    
    def test_customer_table_displayed(self, driver):

        self.login_to_application(driver)

        customer = Customer_List_Page(driver)

        customer.click_customer_management()

        assert customer.is_customer_table_displayed(), \
            "Customer table is not displayed"

    def test_customer_count(self, driver):

        self.login_to_application(driver)

        customer = Customer_List_Page(driver)

        customer.click_customer_management()

        count = customer.get_customer_count()

        print("Total Customer Records:", count)

        assert count > 0, \
            "No customer records found"


    def test_customer_details(self, driver):

        self.login_to_application(driver)

        customer = Customer_List_Page(driver)

        customer.click_customer_management()

        details = customer.get_customer_details("4")

        print("Customer Details:", details)

        assert details == ["4", "21", "Pamela", "Johnson"], \
            "Customer details do not match"

    def test_delete_customer(self, driver):

        customer_id = "REPLACE_WITH_TEST_CUSTOMER_ID"

        if customer_id == "REPLACE_WITH_TEST_CUSTOMER_ID":
            pytest.skip("Configure a dedicated test customer ID")

        self.login_to_application(driver)

        customer = Customer_List_Page(driver)

        customer.click_customer_management()

        assert customer.is_customer_present(customer_id), \
            "Test customer does not exist"

        customer.delete_customer(customer_id)

        assert customer.is_customer_deleted(customer_id), \
            "Customer was not deleted"

