from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class cart_icon_page(BasePage):

    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")

    def is_cart_icon_visible(self):
        return self.is_visible(self.CART_ICON)
