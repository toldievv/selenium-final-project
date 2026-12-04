from .base_page import BasePage
from .locators import ProductPageLocators as L

class ProductPage(BasePage):
    def add_product_to_basket(self):
        self.click(L.ADD_TO_BASKET_BUTTON)

    def get_product_name(self):
        return self.find(L.PRODUCT_NAME).text

    def get_product_price(self):
        return self.find(L.PRODUCT_PRICE).text

    def should_be_correct_product_name(self, name):
        actual = self.find(L.PRODUCT_MESSAGE).text
        assert actual == name, f"Expected {name!r}, got {actual!r}"

    def should_be_correct_basket_price(self, price):
        actual = self.find(L.BASKET_PRICE).text
        assert actual == price, f"Expected {price!r}, got {actual!r}"

    def should_not_be_success_message(self):
        assert self.is_not_element_present(*L.SUCCESS_MESSAGE), "Success message is present"

    def should_disappear_success_message(self):
        assert self.is_disappeared(*L.SUCCESS_MESSAGE), "Success message did not disappear"
