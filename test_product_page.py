import uuid
import pytest
from .pages.product_page import ProductPage
from .pages.basket_page import BasketPage
from .pages.login_page import LoginPage

URL = "https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"

@pytest.mark.need_review
def test_guest_can_add_product_to_basket(browser):
    page = ProductPage(browser, URL + "?promo=offer0")
    page.open()
    name, price = page.get_product_name(), page.get_product_price()
    page.add_product_to_basket()
    page.solve_quiz_and_get_code()
    page.should_be_correct_product_name(name)
    page.should_be_correct_basket_price(price)

@pytest.mark.parametrize("offer", [
    *[f"offer{i}" for i in range(7)],
    pytest.param("offer7", marks=pytest.mark.xfail(reason="Known incorrect product name")),
    "offer8", "offer9"
])
def test_guest_can_add_promotional_product_to_basket(browser, offer):
    page = ProductPage(browser, f"{URL}?promo={offer}")
    page.open()
    name, price = page.get_product_name(), page.get_product_price()
    page.add_product_to_basket()
    page.solve_quiz_and_get_code()
    page.should_be_correct_product_name(name)
    page.should_be_correct_basket_price(price)

def test_guest_cant_see_success_message(browser):
    page = ProductPage(browser, URL)
    page.open()
    page.should_not_be_success_message()

@pytest.mark.xfail(reason="Adding a product displays a success message")
def test_guest_cant_see_success_message_after_adding_product_to_basket(browser):
    page = ProductPage(browser, URL)
    page.open()
    page.add_product_to_basket()
    page.should_not_be_success_message()

@pytest.mark.xfail(reason="Success message does not disappear automatically")
def test_message_disappeared_after_adding_product_to_basket(browser):
    page = ProductPage(browser, URL)
    page.open()
    page.add_product_to_basket()
    page.should_disappear_success_message()

def test_guest_should_see_login_link_on_product_page(browser):
    page = ProductPage(browser, URL)
    page.open()
    page.should_be_login_link()

@pytest.mark.need_review
def test_guest_can_go_to_login_page_from_product_page(browser):
    page = ProductPage(browser, URL)
    page.open()
    page.go_to_login_page()
    LoginPage(browser, browser.current_url).should_be_login_page()

@pytest.mark.need_review
def test_guest_cant_see_product_in_basket_opened_from_product_page(browser):
    page = ProductPage(browser, URL)
    page.open()
    page.go_to_basket_page()
    BasketPage(browser, browser.current_url).should_be_empty_basket()

class TestUserAddToBasketFromProductPage:
    @pytest.fixture(autouse=True)
    def setup(self, browser):
        login = LoginPage(browser, "https://selenium1py.pythonanywhere.com/accounts/login/")
        login.open()
        login.register_new_user(f"{uuid.uuid4().hex}@example.com", "SafeTestPassword!739")
        login.should_be_authorized_user()

    def test_user_cant_see_success_message(self, browser):
        page = ProductPage(browser, URL)
        page.open()
        page.should_not_be_success_message()

    @pytest.mark.need_review
    def test_user_can_add_product_to_basket(self, browser):
        page = ProductPage(browser, URL)
        page.open()
        name, price = page.get_product_name(), page.get_product_price()
        page.add_product_to_basket()
        page.should_be_correct_product_name(name)
        page.should_be_correct_basket_price(price)
