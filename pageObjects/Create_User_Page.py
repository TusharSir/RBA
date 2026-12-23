# email
# password
# login button
# menu button
# logout

from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pageObjects.Login_Page import Login_Page_Class
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Registration_Page_Class():
    text_name_id = "username"
    text_password_id = "password"
    text_email_id = "email"
    text_phone_id = "phone"
    button_create_user_xpath = "//button[@id='createUserButton']"
    message_xpath = "//strong[normalize-space()='Success:']"
    table_rows = (By.XPATH, "//table/tbody/tr[1]/td[4]")
    edit_button = (By.XPATH, "//table/tbody/tr[1]/td[4]/form[1]/button")
    delete_button = (By.XPATH, "//table/tbody/tr[1]/td[4]/form[2]/button")



def __init__(self, driver):
 self.driver = driver

def enter_username(self,username):
        # Wait to load menu button
 self.driver.find_element(By.ID, self.text_name_id).send_keys(username)

def enter_password(self,password):
    self.driver.find_element(By.ID, self.text_password_id).send_keys(password)

def enter_email(self, email):
        self.driver.find_element(By.ID, self.text_email_id).send_keys(email)

def enter_phone(self, phone):
        self.driver.find_element(By.ID, self.text_phone_id).send_keys(phone)



def Click_Create_User(self):
        element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.button_create_user_xpath))
        )
        element.click()

def Verify_Create_User(self):
        try:
            # Wait for the message element to become visible
            element = WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(
                    (By.XPATH, self.message_xpath)
                )
            )

            # Scroll to the message element
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

            return "pass"

        except:
            return "fail"


