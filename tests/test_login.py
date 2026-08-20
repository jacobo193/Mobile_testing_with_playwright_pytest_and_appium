import time
import pytest
from appium.webdriver.common.appiumby import AppiumBy

from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from utils.credentials_provider import CredentialsProvider

credentials = CredentialsProvider()
def test_app_open_successfully(driver):
    time.sleep(5)
    assert driver.current_activity is not None



def test_success_login(driver):

    username, password = credentials.get_credentials("valid_user")
    login_page = LoginPage(driver)
    login_page.login(username, password)
    products_page = ProductsPage(driver)
    assert products_page.is_title_displayed()
    assert products_page.get_title_text() == "PRODUCTS"

@pytest.mark.parametrize("user_key, mensaje_esperado", [
    ("locked_user", "Sorry, this user has been locked out."),
])
def test_login_failed(driver, user_key, mensaje_esperado):
    username, password = credentials.get_credentials(user_key)
    login_page = LoginPage(driver)
    login_page.login(username, password)
    error_msg = login_page.get_error_message()
    assert error_msg == mensaje_esperado