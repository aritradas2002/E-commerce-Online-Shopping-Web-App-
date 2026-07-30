from pages.Login_page import LoginPage
from pages.inventory_page import InventoryPage



class TestRandomProducts:

    def test_random_product_selection(self, driver):

        login = LoginPage(driver)
        inventory = InventoryPage(driver)

        login.login("standard_user", "secret_sauce")

        selected_products = inventory.get_random_products()

        print("\nRandomly Selected Products\n")

        for index, product in enumerate(selected_products, start=1):
            print(f"Product {index}")
            print(f"Name : {product['name']}")
            print(f"Price: {product['price']}")
            print("---------------------------")

        assert len(selected_products) == 4