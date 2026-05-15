import os
from dotenv import load_dotenv
from playwright.sync_api import expect

load_dotenv()


class LoginPage:

    def __init__(self, page):

        self.page = page

        self.base_url = os.getenv("BASE_URL")

        self.username_input = page.locator("#user-name")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")

    def open(self):
        self.page.goto(self.base_url)

    def login(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def verify_login_successful(self):
        expect(self.page).to_have_url(
            "https://www.saucedemo.com/inventory.html"
        )