

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Customer_List_Page:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    customer_list_heading = (
        By.XPATH, "//h1[normalize-space()='Customer List']"
    )

    customer_table = (
        By.XPATH, "//table/tbody"
    )

    customer_rows = (
        By.XPATH, "//table/tbody/tr"
    )

    customer_management_link = (
        By.XPATH, "//a[contains(.,'Customer Management')]"
    )

    def click_customer_management(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self.customer_management_link
            )
        ).click()

    def is_customer_list_displayed(self):
        try:
            return self.wait.until(
                EC.visibility_of_element_located(
                    self.customer_list_heading
                )
            ).is_displayed()
        except:
            return False

    def get_customer_count(self):
        rows = self.wait.until(
            EC.presence_of_all_elements_located(
                self.customer_rows
            )
        )
        return len(rows)


    def is_customer_table_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(
                self.customer_table
            )
        ).is_displayed()

    def is_customer_present(self, customer_id):

        customer_xpath = (
            f"//table/tbody/tr[td[1][normalize-space()='{customer_id}']]"
        )

        try:
            element = self.wait.until(
                EC.visibility_of_element_located(
                    (By.XPATH, customer_xpath)
                )
            )
            return element.is_displayed()

        except:
            return False

    
    def get_customer_details(self, customer_id):

        customer_xpath = (
            f"//table/tbody/tr[td[1][normalize-space()='{customer_id}']]"
        )

        row = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, customer_xpath)
            )
        )

        return [td.text for td in row.find_elements(By.TAG_NAME, "td")[:4]]


    def edit_customer(self, customer_id):

        edit_xpath = (
            f"//table/tbody/tr[td[1][normalize-space()='{customer_id}']]"
            f"/td[5]//button[normalize-space()='Edit']"
        )

        self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, edit_xpath)
            )
        ).click()

    def delete_customer(self, customer_id):

        delete_xpath = (
            f"//table/tbody/tr[td[1][normalize-space()='{customer_id}']]"
            f"/td[5]//button[normalize-space()='Delete']"
        )

        self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, delete_xpath)
            )
        ).click()


    def is_customer_deleted(self, customer_id):

        customer_xpath = (
            f"//table/tbody/tr[td[1][normalize-space()='{customer_id}']]"
        )

        try:
            self.wait.until(
                EC.invisibility_of_element_located(
                    (By.XPATH, customer_xpath)
                )
            )
            return True

        except:
            return False
