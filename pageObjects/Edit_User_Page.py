from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Edit_User_Page:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Locators
    username_textbox = (By.ID, "username")
    password_textbox = (By.ID, "password")
    email_textbox = (By.ID, "email")
    phone_textbox = (By.ID, "phone")

    save_changes_button = (
        By.XPATH,
        "//form[@action='/update-user']//button"
    )

    # Action Methods

    def get_username(self):
        return self.wait.until(
            EC.visibility_of_element_located(
                self.username_textbox
            )
        ).get_attribute("value")

    def enter_password(self, password):
        element = self.wait.until(
            EC.visibility_of_element_located(
                self.password_textbox
            )
        )
        element.clear()
        element.send_keys(password)

    def enter_email(self, email):
        element = self.wait.until(
            EC.visibility_of_element_located(
                self.email_textbox
            )
        )
        element.clear()
        element.send_keys(email)

    def enter_phone(self, phone):
        element = self.wait.until(
            EC.visibility_of_element_located(
                self.phone_textbox
            )
        )
        element.clear()
        element.send_keys(phone)

    def click_save_changes(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self.save_changes_button
            )
        ).click()

    def is_edit_user_form_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//form[@action='/update-user']")
            )
        ).is_displayed()
