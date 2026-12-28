
from pageObjects.Login_Page import Login_Page
from pageObjects.Customer_List_Page import Customer_List_Page
from pageObjects.Edit_Customer_Page import Edit_Customer_Page
from Utilities.Read_Config import Read_Config


class Test_Bankapp_Edit_Customer:

    username = Read_Config.get_username()
    password = Read_Config.get_password()

    def login_to_application(self, driver):

        login = Login_Page(driver)

        login.enter_username(self.username)
        login.enter_password(self.password)
        login.click_login()

    def test_edit_customer_form(self, driver):

        self.login_to_application(driver)

        customer_list = Customer_List_Page(driver)

        customer_list.click_customer_management()

        customer_list.edit_customer("4")

        edit_customer = Edit_Customer_Page(driver)

        assert edit_customer.is_edit_customer_form_displayed(), \
            "Edit Customer form is not displayed"

    
    def test_update_customer_details(self, driver):

        self.login_to_application(driver)

        customer_list = Customer_List_Page(driver)

        customer_list.click_customer_management()

        customer_list.edit_customer("4")

        edit_customer = Edit_Customer_Page(driver)

        assert edit_customer.is_edit_customer_form_displayed(), \
            "Edit Customer form is not displayed"

    
        edit_customer.enter_first_name("Gangadhar")
        edit_customer.enter_last_name("Khelge")
        edit_customer.enter_address("Hira Hingoli Kalmanuri")
        edit_customer.enter_city("Hingoli")

        assert edit_customer.get_first_name() == "Gangadhar"
        assert edit_customer.get_last_name() == "Khelge"


        edit_customer.click_update_customer()




