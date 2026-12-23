"""Page Object for FR-013 Create Account.

The selectors below are examples and MUST be checked against the real page
using Chrome DevTools before running the test.
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Create_Account_Page_Class:
    # Replace selectors with exact attributes from your application.
    text_customer_id = (By.ID, "customerId")
    dropdown_account_type = (By.ID, "accountTypeId")
    text_balance = (By.ID, "balance")
    button_create_account = (By.XPATH, "//button[@type='submit']")

    # Adjust these based on the actual confirmation UI.
    success_message = (
        By.XPATH,
        "//div[@role='status']",
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        self._result_text = ""

    def enter_customer_id(self, customer_id):
        field = self.wait.until(EC.visibility_of_element_located(self.text_customer_id))
        field.clear()
        field.send_keys(str(customer_id))

    def select_account_type(self, account_type_value):
        element = self.wait.until(EC.element_to_be_clickable(self.dropdown_account_type))
        Select(element).select_by_value(str(account_type_value))

    def enter_balance(self, balance):
        field = self.wait.until(EC.visibility_of_element_located(self.text_balance))
        field.clear()
        field.send_keys(str(balance))

    def click_create_account(self):
        button = self.wait.until(EC.element_to_be_clickable(self.button_create_account))
        button.click()

    # def get_success_message(self):
    #     element = self.wait.until(EC.visibility_of_element_located(self.success_message))
    #     return element.text.strip()

    def get_success_message(self):
        element = self.wait.until(
            EC.visibility_of_element_located(self.success_message)
        )
        return element.text.strip()




