from pages.Login_page import LoginPage
from pages.ProductsPage  import ProductsPage



class TestAddToCart:


    def test_add_selected_products(self, driver):

        login = LoginPage(driver)
        select_product_to_cart_validate = ProductsPage(driver)

        # Login
        login.login("standard_user", "secret_sauce")

        # Add 4 random products
        products=select_product_to_cart_validate.add_random_products_to_cart()

        print("\nSelected Products Added To Cart\n")

        for product in products:
            print(f"Product : {product['name']}")
            print(f"Price   : {product['price']}")
            print("---------------------------")

        cart_count = select_product_to_cart_validate.get_cart_count()

        print(f"Cart Badge Count : {cart_count}")

        assert cart_count == "4", "Cart count is incorrect."