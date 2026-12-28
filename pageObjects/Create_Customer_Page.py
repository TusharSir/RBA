

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Create_Customer_Page:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    
    user_id = (By.ID, "userId")
    first_name = (By.ID, "firstName")
    last_name = (By.ID, "lastName")
    date_of_birth = (By.ID, "dateOfBirth")
    address = (By.ID, "address")
    city = (By.ID, "city")
    state = (By.ID, "state")
    zip_code = (By.ID, "zipCode")

    create_customer_button = (By.ID, "createCustomerBtn")
    success_message = (By.ID, "generalSuccess")


    def enter_user_id(self, userId):
        element = self.wait.until(
            EC.visibility_of_element_located(self.user_id)
        )
        element.clear()
        element.send_keys(userId)

    
    def enter_first_name(self, firstName):
        element = self.wait.until(
            EC.visibility_of_element_located(self.first_name)
        )
        element.clear()
        element.send_keys(firstName)


    def enter_last_name(self, lastName):
        element = self.wait.until(
            EC.visibility_of_element_located(self.last_name)
        )
        element.clear()
        element.send_keys(lastName)

    
    def enter_date_of_birth(self, dob):
        element = self.wait.until(
            EC.visibility_of_element_located(self.date_of_birth)
        )
        element.send_keys(dob)

    def enter_address(self, customerAddress):
        element = self.wait.until(
            EC.visibility_of_element_located(self.address)
        )
        element.clear()
        element.send_keys(customerAddress)

    def enter_city(self, customerCity):
        element = self.wait.until(
            EC.visibility_of_element_located(self.city)
        )
        element.clear()
        element.send_keys(customerCity)


    def enter_state(self, customerState):
        element = self.wait.until(
            EC.visibility_of_element_located(self.state)
        )
        element.clear()
        element.send_keys(customerState)


    def enter_zip_code(self, zipCode):
        element = self.wait.until(
            EC.visibility_of_element_located(self.zip_code)
        )
        element.clear()
        element.send_keys(zipCode)

    def click_create_customer(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self.create_customer_button
            )
        ).click()

    def get_success_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(
                self.success_message
            )
        ).text


    def create_customer(self, userId, firstName, lastName,
                        dob, customerAddress, customerCity,
                        customerState, zipCode):

        self.enter_user_id(userId)
        self.enter_first_name(firstName)
        self.enter_last_name(lastName)
        self.enter_date_of_birth(dob)
        self.enter_address(customerAddress)
        self.enter_city(customerCity)
        self.enter_state(customerState)
        self.enter_zip_code(zipCode)

        self.click_create_customer()
