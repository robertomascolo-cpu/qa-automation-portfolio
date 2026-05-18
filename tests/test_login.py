from pages.login_page import LoginPage
from data.login_data import valid_user
import pytest

@pytest.mark.smoke
def test_valid_login(page):

    login_page = LoginPage(page)

    login_page.open()

    login_page.login(
        valid_user["username"],
        valid_user["password"]
    )

    login_page.verify_login_successful()