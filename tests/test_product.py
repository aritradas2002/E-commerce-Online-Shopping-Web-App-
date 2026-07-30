from pages.Login_page import LoginPage
from pages.products_page import ProductsPage

class TestSortProducts:

    def test_sort_price_low_to_high(self, driver):

        login = LoginPage(driver)
        products = ProductsPage(driver)

        login.login("standard_user", "secret_sauce")

        products.select_sort_option("Price (low to high)")

        actual_prices = products.get_product_prices()
        expected_prices = sorted(actual_prices)

        print("\nActual Prices :", actual_prices)
        print("Expected Prices:", expected_prices)

        assert actual_prices == expected_prices

        print("\nPASS : Products sorted by Price (Low to High)")