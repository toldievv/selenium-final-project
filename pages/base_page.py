import math
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .locators import BasePageLocators

class BasePage:
    def __init__(self, browser, url):
        self.browser = browser
        self.url = url

    def open(self):
        self.browser.get(self.url)

    def find(self, locator, timeout=10):
        return WebDriverWait(self.browser, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def click(self, locator):
        WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable(locator)
        ).click()

    def is_element_present(self, *locator, timeout=4):
        try:
            WebDriverWait(self.browser, timeout).until(
                EC.presence_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def is_not_element_present(self, *locator, timeout=4):
        return not self.is_element_present(*locator, timeout=timeout)

    def is_disappeared(self, *locator, timeout=4):
        try:
            WebDriverWait(self.browser, timeout).until(
                EC.invisibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def go_to_login_page(self):
        self.click(BasePageLocators.LOGIN_LINK)

    def should_be_login_link(self):
        assert self.is_element_present(*BasePageLocators.LOGIN_LINK), "Login link is missing"

    def go_to_basket_page(self):
        self.click(BasePageLocators.BASKET_LINK)

    def should_be_authorized_user(self):
        assert self.is_element_present(*BasePageLocators.USER_ICON), "User is not authorized"

    def solve_quiz_and_get_code(self):
        alert = WebDriverWait(self.browser, 5).until(EC.alert_is_present())
        x = float(alert.text.split()[2])
        alert.send_keys(str(math.log(abs(12 * math.sin(x)))))
        alert.accept()
        try:
            result = WebDriverWait(self.browser, 1).until(EC.alert_is_present())
            print("Your code:", result.text)
            result.accept()
        except TimeoutException:
            pass
