from pages.Login_page import LoginPage
from pages.ProductsPage import ProductsPage
from pages.reset_app_page import ResetAppPage



class TestResetAppState:

    def test_reset_app_state(self, driver):

        login = LoginPage(driver)
        products = ProductsPage(driver)
        reset = ResetAppPage(driver)

        # Login
        login.login("standard_user", "secret_sauce")

        # Add random products
        selected_products = products.add_random_products_to_cart()

        print("\nProducts Added")

        for product in selected_products:
            print(f"{product['name']} - {product['price']}")

        print(f"\nCart Count Before Reset : {products.get_cart_count()}")

        # Reset App State
        reset.open_menu()
        reset.reset_app_state()
        reset.click_all_items()

        # Validate
        if reset.is_cart_empty():
            print("PASS : Reset App State Successful")
            assert True
        else:
            print("FAIL : Cart is not empty")
            assert False