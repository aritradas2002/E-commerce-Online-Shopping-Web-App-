from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class MenuPage(BasePage):

    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_BUTTON = (By.ID, "logout_sidebar_link")
    LOGIN_BUTTON = (By.ID, "login-button")

    def open_menu(self):
        self.click(self.MENU_BUTTON)

    def is_logout_visible(self):
        return self.is_visible(self.LOGOUT_BUTTON)

    def logout(self):
        self.click(self.LOGOUT_BUTTON)

    def is_login_page_displayed(self):
        return self.is_visible(self.LOGIN_BUTTON)