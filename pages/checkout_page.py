from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):

    CHECKOUT_BUTTON = (By.ID, "checkout")

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")

    CONTINUE_BUTTON = (By.ID, "continue")

    SUMMARY_PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    SUMMARY_PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")

    FINISH_BUTTON = (By.ID, "finish")

    SUCCESS_MESSAGE = (By.CLASS_NAME, "complete-header")

    def click_checkout(self):
        self.click(self.CHECKOUT_BUTTON)

    def enter_checkout_information(self, first_name, last_name, postal_code):
        self.enter_text(self.FIRST_NAME, first_name)
        self.enter_text(self.LAST_NAME, last_name)
        self.enter_text(self.POSTAL_CODE, postal_code)

    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)

    def get_order_summary(self):

        names = self.get_elements(self.SUMMARY_PRODUCT_NAMES)
        prices = self.get_elements(self.SUMMARY_PRODUCT_PRICES)

        products = []

        for name, price in zip(names, prices):
            products.append({
                "name": name.text,
                "price": price.text
            })

        return products

    def take_screenshot(self):

        self.driver.save_screenshot("screenshots/order_summary.png")

    def click_finish(self):
        self.click(self.FINISH_BUTTON)

    def get_confirmation_message(self):
        return self.get_text(self.SUCCESS_MESSAGE)