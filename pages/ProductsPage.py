import random
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductsPage(BasePage):

    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "button.btn_inventory")

    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")

    def add_random_products_to_cart(self, count=4):

        names = self.get_elements(self.PRODUCT_NAMES)
        prices = self.get_elements(self.PRODUCT_PRICES)
        buttons = self.get_elements(self.ADD_TO_CART_BUTTONS)

        random_indexes = random.sample(range(len(buttons)), count)

        selected_products = []

        for index in random_indexes:

            buttons[index].click()

            selected_products.append({
                "name": names[index].text,
                "price": prices[index].text
            })

        return selected_products

    def get_cart_count(self):
        return self.get_text(self.CART_BADGE)

    def click_cart(self):
        self.click(self.CART_ICON)