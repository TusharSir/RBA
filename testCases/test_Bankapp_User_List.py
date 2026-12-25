from pageObjects.Login_Page import Login_Page
from pageObjects.User_List_Page import User_List_Page
from pageObjects.Edit_User_Page import Edit_User_Page
from Utilities.Read_Config import Read_Config


class Test_Bankapp_User_List:

    username = Read_Config.get_username()
    password = Read_Config.get_password()

    def test_user_list_page(self, driver):

        login = Login_Page(driver)
        login.enter_username(self.username)
        login.enter_password(self.password)
        login.click_login()


        user_list = User_List_Page(driver)
        user_list.click_user_management()


        assert user_list.is_user_list_displayed()

        assert user_list.is_user_present("Gskh@1")

    def test_edit_user_from_user_list(self, driver):


        login = Login_Page(driver)
        login.enter_username(self.username)
        login.enter_password(self.password)
        login.click_login()


        user_list = User_List_Page(driver)
        user_list.click_user_management()

        user_list.edit_user("Gskh@1")

        edit_user = Edit_User_Page(driver)

        assert edit_user.is_edit_user_form_displayed()
