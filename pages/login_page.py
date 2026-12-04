from urllib.parse import urlparse
from .base_page import BasePage
from .locators import LoginPageLocators as L

class LoginPage(BasePage):
    def should_be_login_page(self):
        assert "login" in urlparse(self.browser.current_url).path, "Wrong login URL"
        assert self.is_element_present(*L.LOGIN_FORM), "Login form is missing"
        assert self.is_element_present(*L.REGISTER_FORM), "Registration form is missing"

    def register_new_user(self, email, password):
        self.find(L.EMAIL).send_keys(email)
        self.find(L.PASSWORD).send_keys(password)
        self.find(L.PASSWORD_CONFIRM).send_keys(password)
        self.click(L.REGISTER_BUTTON)
