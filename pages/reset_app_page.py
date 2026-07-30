from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ResetAppPage(BasePage):

    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    RESET_APP_STATE = (By.ID, "reset_sidebar_link")
    ALL_ITEMS = (By.ID, "inventory_sidebar_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def open_menu(self):
        self.click(self.MENU_BUTTON)

    def reset_app_state(self):
        self.click(self.RESET_APP_STATE)

    def click_all_items(self):
        self.click(self.ALL_ITEMS)

    def is_cart_empty(self):
        return len(self.driver.find_elements(*self.CART_BADGE)) == 0