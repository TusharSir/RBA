from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

class Edit_Account_Page_Class:

    # Replace these locators with the actual application locators
    text_account_id = (By.ID, "accountId")
    button_search = (By.XPATH, "//button[normalize-space()='Search']")

    text_customer_id = (By.ID, "customerId")
    text_account_type = (By.ID, "accountTypeId")
    text_balance = (By.ID, "balance")

    button_update = (By.XPATH, "//button[@type='submit']")

    success_message = (
        By.XPATH,
        "//*[contains(translate(normalize-space(),"
        "'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),"
        "'account updated successfully')]"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def enter_account_id(self, account_id):
        field = self.wait.until(
            EC.visibility_of_element_located(self.text_account_id)
        )
        field.clear()
        field.send_keys(str(account_id))

    def click_search(self):
        self.wait.until(
            EC.element_to_be_clickable(self.button_search)
        ).click()

    def verify_customer_id(self, expected_id):
        field = self.wait.until(
            EC.visibility_of_element_located(self.text_customer_id)
        )
        return field.get_attribute("value") == str(expected_id)

    # def verify_account_type(self, expected_type):
    #     field = self.wait.until(
    #         EC.visibility_of_element_located(self.text_account_type)
    #     )
    #     return field.get_attribute("value") == expected_type

    def verify_account_type(self, expected_type):
        field = self.wait.until(
            EC.visibility_of_element_located(self.text_account_type)
        )

        dropdown = Select(field)

        # Print all available dropdown options
        for option in dropdown.options:
            print(
                "Account Type:", option.text,
                "| Value:", option.get_attribute("value")
            )

        # Get the currently selected visible text
        actual_type = dropdown.first_selected_option.text.strip()

        print("Actual Account Type:", actual_type)
        print("Expected Account Type:", expected_type)

        return actual_type.lower() == expected_type.lower()

    def update_balance(self, balance):
        field = self.wait.until(
            EC.visibility_of_element_located(self.text_balance)
        )
        field.clear()
        field.send_keys(str(balance))

    def click_update_account(self):
        self.wait.until(
            EC.element_to_be_clickable(self.button_update)
        ).click()

    def get_success_message(self):
        message = self.wait.until(
            EC.visibility_of_element_located(self.success_message)
        )
        return message.text.strip()

    