from pages.Login_page import LoginPage
from pages.ProductsPage import ProductsPage
from pages.cart_page import CartPage



class TestCart:

    def test_add_products_to_cart(self, driver):

        login = LoginPage(driver)
        products = ProductsPage(driver)
        cart = CartPage(driver)

        # Login
        login.login("standard_user", "secret_sauce")

        # Add 4 random products
        selected_products = products.add_random_products_to_cart()

        print("\nSelected Products")

        for product in selected_products:
            print(f"Name : {product['name']}")
            print(f"Price: {product['price']}")
            print("--------------------------")

        # Verify cart badge
        cart_count = products.get_cart_count()

        print(f"Cart Count : {cart_count}")

        assert cart_count == "4"

        # Open cart
        products.click_cart()

        # Verify products inside cart
        cart_products = cart.get_cart_products()

        print("\nProducts Inside Cart")

        for product in cart_products:
            print(f"Name : {product['name']}")
            print(f"Price: {product['price']}")
            print("--------------------------")

        assert selected_products == cart_products



