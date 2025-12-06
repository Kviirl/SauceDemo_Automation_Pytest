from selenium.webdriver.common.by import By

from PageObjects.shop import SDShop
from Util.browserUtil import BrowserUtils
class SDLogin(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.username_input = (By.ID,"user-name")
        self.password_input = (By.ID,"password")
        self.submit_button = (By.ID,"login-button")

    def login(self, username, password):
        self.driver.find_element(*self.username_input).send_keys(username)
        self.driver.find_element(*self.password_input).send_keys(password)
        self.driver.find_element(*self.submit_button).click()
        shop_page = SDShop(self.driver)
        return shop_page

