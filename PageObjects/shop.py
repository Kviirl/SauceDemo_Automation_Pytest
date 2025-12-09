from selenium.webdriver.common.by import By

from PageObjects.checkout import SDCheckout
from Util.browserUtil import BrowserUtils


class SDShop(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.product_cards = (By.CSS_SELECTOR, ".inventory_item")
        self.cart_button = (By.XPATH, "//a[@class='shopping_cart_link']")


    def add_product_to_cart(self, product_name):
        products = self.driver.find_elements(*self.product_cards)

        for product in products:
            productName = product.find_element(By.CSS_SELECTOR, ".inventory_item_name").text
            if productName == product_name:
                product.find_element(By.TAG_NAME, "button").click()

    def go_to_cart(self):
        self.driver.find_element(*self.cart_button).click()
        checkout_confirmation = SDCheckout(self.driver)
        return checkout_confirmation
  








