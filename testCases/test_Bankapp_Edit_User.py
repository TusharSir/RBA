from pageObjects.Login_Page import Login_Page
from pageObjects.User_List_Page import User_List_Page
from pageObjects.Edit_User_Page import Edit_User_Page
from Utilities.Read_Config import Read_Config


class Test_Bankapp_Edit_User:
    username = Read_Config.get_username()
    password = Read_Config.get_password()

    def test_edit_user(self, driver):
        login = Login_Page(driver)
        login.enter_username(self.username)
        login.enter_password(self.password)
        login.click_login()

        user_list = User_List_Page(driver)
        user_list.click_user_list()

        user_list.edit_user("Gskh@1")

        edit_user = Edit_User_Page(driver)

        edit_user.enter_email("gangadharkhelge06@gmail.com")
        edit_user.enter_phone("09870023424")

        edit_user.click_save_changes()

        assert not edit_user.is_edit_user_form_displayed()
