from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):

    CART_PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CART_PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")

    def get_cart_products(self):

        names = self.get_elements(self.CART_PRODUCT_NAMES)
        prices = self.get_elements(self.CART_PRODUCT_PRICES)

        products = []

        for name, price in zip(names, prices):

            products.append({
                "name": name.text,
                "price": price.text
            })

        return products