
"""
Page Object for FR-015 - Search Accounts
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Search_Accounts_Page_Class:

    # Verify IDs against the actual application DOM
    text_account_id = (By.ID, "accountId")
    button_search_account = (
        By.XPATH, "//button[normalize-space()='Search Account']"
    )

    search_result = (By.XPATH, "//table//tbody/tr")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def enter_account_id(self, account_id):
        field = self.wait.until(
            EC.visibility_of_element_located(self.text_account_id)
        )
        field.clear()
        field.send_keys(str(account_id))

    def click_search_account(self):
        button = self.wait.until(
            EC.element_to_be_clickable(self.button_search_account)
        )
        button.click()

    def get_search_result(self):
        result = self.wait.until(
            EC.visibility_of_element_located(self.search_result)
        )
        return result.text.strip()
