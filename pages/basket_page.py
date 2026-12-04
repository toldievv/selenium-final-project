from .base_page import BasePage
from .locators import BasketPageLocators as L

class BasketPage(BasePage):
    def should_be_empty_basket(self):
        assert self.is_not_element_present(*L.BASKET_ITEMS), "Basket contains products"
        assert self.is_element_present(*L.EMPTY_BASKET), "Empty basket message is missing"
        lang = self.browser.execute_script("return document.documentElement.lang").lower()
        messages = {"en": "Your basket is empty", "fr": "Votre panier est vide",
                    "es": "Tu carrito esta vacío", "ru": "Ваша корзина пуста"}
        if lang.split("-")[0] in ("en", "fr", "ru"):
            assert messages[lang.split("-")[0]].casefold() in self.find(L.EMPTY_BASKET).text.casefold()
