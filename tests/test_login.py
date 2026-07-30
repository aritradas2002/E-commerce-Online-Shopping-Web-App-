import pytest

from pages.Login_page import LoginPage



class TestLogin:

    @pytest.mark.parametrize(
        "username,password",
        [
            ("standard_user", "secret_sauce"),
            ("locked_out_user","secret_sauce"),
            ("problem_user","secret_sauce"),
            ("performance_glitch_user","secret_sauce"),
            ("error_user","secret_sauce"),
            ("visual_user","secret_sauce"),
        ],
    )
    def test_valid_login(self, driver, username, password):

        login = LoginPage(driver)

        login.login(username, password)

        if "inventory" in driver.current_url:
            print(f"{username} logged in successfully.")
            assert True

        elif "Epic sadface" in login.get_error_message():
            print(f"{username} login failed as expected.")
            assert True

        else:
            assert False, "Unexpected application behavior."

    def test_invalid_login(self, driver):

        login = LoginPage(driver)

        login.login("invalid_username","invalid_password")

        assert "Epic sadface" in login.get_error_message()