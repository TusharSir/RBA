from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class User_List_Page:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Locators
    user_management_link = (
        By.XPATH,
        "//*[self::a or self::button][normalize-space()='User Management']"
    )

    user_table = (By.XPATH, "//table")
    user_table_body = (By.XPATH, "//table/tbody")

    # Navigation
    def click_user_management(self):
        self.wait.until(
            EC.element_to_be_clickable(self.user_management_link)
        ).click()

    # Verify User List
    def is_user_list_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.user_table)
        ).is_displayed()

    # Verify a particular user exists
    def is_user_present(self, username):
        user_row = (
            By.XPATH,
            f"//table/tbody/tr[td[2][normalize-space()='{username}']]"
        )

        try:
            return self.wait.until(
                EC.visibility_of_element_located(user_row)
            ).is_displayed()
        except Exception:
            return False

    # Click Edit button for a particular user
    def edit_user(self, username):
        edit_button = (
            By.XPATH,
            f"//table/tbody/tr[td[2][normalize-space()='{username}']]"
            "//button[normalize-space()='Edit']"
        )

        self.wait.until(
            EC.element_to_be_clickable(edit_button)
        ).click()

    # Click Delete button for a particular user
    def delete_user(self, username):
        delete_button = (
            By.XPATH,
            f"//table/tbody/tr[td[2][normalize-space()='{username}']]"
            "//button[normalize-space()='Delete']"
        )

        self.wait.until(
            EC.element_to_be_clickable(delete_button)
        ).click()

