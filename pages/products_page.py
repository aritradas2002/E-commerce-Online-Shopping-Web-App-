from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class ProductsPage(BasePage):

    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")

    def select_sort_option(self, option):

        dropdown = Select(self.get_element(self.SORT_DROPDOWN))
        dropdown.select_by_visible_text(option)

    def get_product_names(self):

        return [
            item.text
            for item in self.get_elements(self.PRODUCT_NAMES)
        ]

    def get_product_prices(self):

        return [
            float(price.text.replace("$", ""))
            for price in self.get_elements(self.PRODUCT_PRICES)
        ]