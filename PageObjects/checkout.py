from selenium.webdriver.common.by import By

from PageObjects.overview import SDOverview
from Util.browserUtil import BrowserUtils


class SDCheckout(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.checkout_button = (By.CSS_SELECTOR, "#checkout")
        self.firstname_input = (By.XPATH, "//input[@id='first-name']")
        self.lastname_input = (By.XPATH, "//input[@id='last-name']")
        self.zip_code_input = (By.XPATH, "//input[@id='postal-code']")
        self.continue_button = (By.XPATH, "//input[@id='continue']")

    def checkout(self):
        self.driver.find_element(*self.checkout_button).click()

    def enter_details(self, firstname, lastname, zip_code):
        self.driver.find_element(*self.firstname_input).send_keys(firstname)
        self.driver.find_element(*self.lastname_input).send_keys(lastname)
        self.driver.find_element(*self.zip_code_input).send_keys(zip_code)


    def overview(self):
        self.driver.find_element(*self.continue_button).click()
        checkout_overview = SDOverview(self.driver)
        return checkout_overview



