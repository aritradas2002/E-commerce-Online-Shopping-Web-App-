from pages.Login_page import LoginPage
from pages.menu_page import MenuPage



class TestLogout:

    def test_logout(self, driver):

        login = LoginPage(driver)
        menu = MenuPage(driver)

        # Login
        login.login("standard_user", "secret_sauce")

        # Verify inventory page
        assert "inventory" in driver.current_url

        # Open menu
        menu.open_menu()

        # Verify logout button is visible
        assert menu.is_logout_visible(), "Logout button is not visible"

        # Logout
        menu.logout()

        # Verify user is redirected to login page
        assert menu.is_login_page_displayed(), "User is not redirected to login page"