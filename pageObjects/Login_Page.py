# email
# password
# login button
# menu button
# logout
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class Login_Page_Class:
    text_email_id = "username"
    text_password_id = "password"
    button_login_id = "loginButton"
    link_menu_Xpath = "//div[@class='username']"
    link_logout_xpath = "//span[normalize-space()='Logout']"

    def __init__(self, driver):
        self.driver = driver

    def enter_email(self,email):
        self.driver.find_element(By.ID, self.text_email_id).send_keys(email)

    def enter_password(self,password):
        self.driver.find_element(By.ID, self.text_password_id).send_keys(password)

    def click_submit(self):
        self.driver.find_element(By.ID, self.button_login_id).click()

    def click_menu(self):
        self.driver.find_element(By.XPATH, self.link_menu_Xpath).click()

    def click_logout(self):
        self.driver.find_element(By.XPATH, self.link_logout_xpath).click()

    def verify_menu(self):
        try:
            # Wait to load menu button
            WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, self.link_menu_Xpath)))
            return "Pass"
        except:
            return "Fail"



