import json

import pytest


from PageObjects.login import SDLogin
test_data_path = 'data/saucedemodata.json'
with open(test_data_path) as f:
    test_data = json.load(f)
    test_list = test_data["data"]

@pytest.mark.smoke
@pytest.mark.parametrize("test_list_item",test_list)
def test_e2e(browserInstance,test_list_item):
    driver = browserInstance
    driver.get("https://www.saucedemo.com/")
    loginPage = SDLogin(driver)
    print(loginPage.getTitle())
    shop_page = loginPage.login(test_list_item["userEmail"], test_list_item["userPassword"])
    shop_page.add_product_to_cart(test_list_item["productName"])
    print(shop_page.getTitle())
    checkout_confirmation = shop_page.go_to_cart()
    checkout_confirmation.checkout()
    checkout_confirmation.enter_details(test_list_item["firstname"], test_list_item["lastname"], test_list_item["zip_code"])
    print(checkout_confirmation.getTitle())
    checkout_overview = checkout_confirmation.overview()
    checkout_overview.checkout_order()
    print(checkout_overview.getTitle())


