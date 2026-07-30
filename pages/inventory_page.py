import random
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class InventoryPage(BasePage):

    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, ".btn_inventory")

    def get_random_products(self, count=4):

        names = self.get_elements(self.PRODUCT_NAMES)
        prices = self.get_elements(self.PRODUCT_PRICES)

        products = []

        for name, price in zip(names, prices):
            products.append({
                "name": name.text,
                "price": price.text
            })

        selected_products = random.sample(products, count)

        return selected_products