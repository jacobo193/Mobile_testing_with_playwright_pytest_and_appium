from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class LoginPage(BasePage):

    USERNAME_FIELD = (AppiumBy.ACCESSIBILITY_ID, "test-Username")
    PASSWORD_FIELD = (AppiumBy.ACCESSIBILITY_ID, "test-Password")
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-LOGIN")
    ERROR_MESSAGE = (AppiumBy.XPATH, "//android.widget.TextView[@text='Sorry, this user has been locked out.']")

    def write_user_name(self, texto):
        field = self.wait.until(EC.presence_of_element_located(self.USERNAME_FIELD))
        field.send_keys(texto)

    def write_password(self, texto):
        field = self.wait.until(EC.presence_of_element_located((self.PASSWORD_FIELD)))
        field.send_keys(texto)

    def click_login(self):
        button = self.wait.until(EC.presence_of_element_located((self.LOGIN_BUTTON)))
        button.click()

    def login(self, usuario, password):
        self.write_user_name(usuario)
        self.write_password(password)
        self.click_login()

    def get_error_message(self):
         element = self.wait.until(EC.presence_of_element_located((self.ERROR_MESSAGE)))
         return element.text