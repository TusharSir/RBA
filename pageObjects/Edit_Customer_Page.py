
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Edit_Customer_Page:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)


    user_id = (By.ID, "userId")
    first_name = (By.ID, "firstName")
    last_name = (By.ID, "lastName")
    date_of_birth = (By.ID, "dateOfBirth")
    address = (By.ID, "address")
    city = (By.ID, "city")


    
    update_button = (
        By.XPATH,
        "//form//button[@type='submit']"
    )


    def is_edit_customer_form_displayed(self):

        try:
            return self.wait.until(
                EC.visibility_of_element_located(
                    self.user_id
                )
            ).is_displayed()

        except:
            return False

    def enter_user_id(self, user_id):

        element = self.wait.until(
            EC.visibility_of_element_located(self.user_id)
        )
        element.clear()
        element.send_keys(user_id)

    def enter_first_name(self, first_name):

        element = self.wait.until(
            EC.visibility_of_element_located(self.first_name)
        )
        element.clear()
        element.send_keys(first_name)

    def enter_last_name(self, last_name):

        element = self.wait.until(
            EC.visibility_of_element_located(self.last_name)
        )
        element.clear()
        element.send_keys(last_name)

    def enter_date_of_birth(self, dob):

        element = self.wait.until(
            EC.visibility_of_element_located(self.date_of_birth)
        )
        element.clear()
        element.send_keys(dob)

    def enter_address(self, address):

        element = self.wait.until(
            EC.visibility_of_element_located(self.address)
        )
        element.clear()
        element.send_keys(address)


    def enter_city(self, city):

        element = self.wait.until(
            EC.visibility_of_element_located(self.city)
        )
        element.clear()
        element.send_keys(city)

    def get_first_name(self):

        return self.wait.until(
            EC.visibility_of_element_located(
                self.first_name
            )
        ).get_attribute("value")

    def get_last_name(self):

        return self.wait.until(
            EC.visibility_of_element_located(
                self.last_name
            )
        ).get_attribute("value")

    def click_update_customer(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.update_button
            )
        ).click()
