from selenium.webdriver.common.by import By

from Util.browserUtil import BrowserUtils


class SDCheckout(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.checkout_button = (By.XPATH, "//button[@id='checkout]")
        self.firstname_input = (By.XPATH, "//input[@id='first-name']")
        self.lastname_input = (By.XPATH, "//input[@id='last-name']")
        self.zip_code_input = (By.XPATH, "//input[@id='postal-code']")
        self.validate_button = (By.XPATH, "//input[@id='continue']")

    def checkout(self):
        self.driver.find_element(*self.checkout_button).click()

    def enter_details(self, firstname, lastname, postal):
        self.driver.find_element(*self.firstname_input).send_keys(firstname)
        self.driver.find_element(*self.lastname_input).send_keys(lastname)
        self.driver.find_element(*self.zip_code_input).send_keys(postal)

    def validate_order(self):
        self.driver.find_element(*self.validate_button).click()


