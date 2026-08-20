from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class ProductsPage(BasePage):

    PRODUCTS_TITLE = (AppiumBy.XPATH, "//android.widget.TextView[@text='PRODUCTS']")

    def get_title_text(self):
        element = self.wait.until(EC.presence_of_element_located(self.PRODUCTS_TITLE))
        return element.text

    def is_title_displayed(self):
        element = self.wait.until(EC.visibility_of_element_located(self.PRODUCTS_TITLE))
        return element.is_displayed()