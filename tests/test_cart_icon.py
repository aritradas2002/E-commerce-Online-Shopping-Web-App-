from pages.Login_page import LoginPage
from pages.cart_icon_page import cart_icon_page



class TestCartIcon:

    def test_cart_icon_visibility(self, driver):

        login = LoginPage(driver)
        cart_icon= cart_icon_page(driver)

        # Login
        login.login("standard_user", "secret_sauce")

        # Verify login is successful

        if cart_icon.is_cart_icon_visible():
          print("Cart icon is visible.")
          assert True
        else:
          assert False, "Cart icon is not visible."