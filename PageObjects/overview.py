from selenium.webdriver.common.by import By

from Util.browserUtil import BrowserUtils


class SDOverview(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.finish_button = (By.XPATH, "//button[@id='finish']")

    def checkout_order(self):
        self.driver.find_element(*self.finish_button).click()
