from pages.login_page import LoginPage

def test_valid_login(page):

    login_page = LoginPage(page)

    login_page.open()

    login_page.login(
        "standard_user",
        "secret_sauce"
    )

    login_page.verify_login_successful()