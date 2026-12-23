
"""
Page Object for FR-014 - Account List
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Account_List_Page_Class:

    # Verify this locator against the actual application DOM.
    account_rows = (By.XPATH, "//table//tbody/tr")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def get_account_list(self):

        rows = self.wait.until(
            EC.presence_of_all_elements_located(self.account_rows)
        )

        account_data = []

        for row in rows:
            account_data.append(row.text.strip())

        return account_data

    def verify_account_details(self, account_id, customer_id,
                               account_type, balance):

        rows = self.get_account_list()

        for row in rows:
            row_text = row.lower()

            if (
                str(account_id) in row_text
                and str(customer_id) in row_text
                and account_type.lower() in row_text
                and str(balance) in row_text
            ):
                return True

        return False
