from pages.Login_page import LoginPage
from pages.ProductsPage import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


class TestCheckout:

    def test_complete_checkout(self, driver):

        login = LoginPage(driver)
        products = ProductsPage(driver)
        cart = CartPage(driver)
        checkout = CheckoutPage(driver)

        # Login
        login.login("standard_user","secret_sauce")

        # Add 4 random products
        selected_products = products.add_random_products_to_cart()

        print("\nSelected Products")

        for product in selected_products:
            print(product)

        # Open Cart
        products.click_cart()

        # Verify products inside cart
        cart_products = cart.get_cart_products()

        assert selected_products == cart_products

        print("\nCart Validation Successful")

        # Checkout
        checkout.click_checkout()

        # Enter user details
        checkout.enter_checkout_information(
            "Aritra",
            "Das",
            "700001"
        )

        checkout.click_continue()

        # Order Summary
        summary_products = checkout.get_order_summary()

        print("\nOrder Summary")

        for product in summary_products:
            print(product)

        # Validate Summary
        assert selected_products == summary_products

        # Capture Screenshot
        checkout.take_screenshot()

        print("\nScreenshot Captured Successfully")

        # Finish Order
        checkout.click_finish()

        confirmation = checkout.get_confirmation_message()

        print("\nConfirmation Message")
        print(confirmation)

        assert confirmation == "Thank you for your order!"