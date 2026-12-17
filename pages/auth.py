import re

import allure
from playwright.sync_api import Page, expect


class AuthPage:
    def __init__(self, page: Page):
        self.accountListsLink = page.get_by_role(
            "link", name="Hello, sign in Account & Lists"
        )
        self.emailTextbox = page.get_by_role(
            "textbox", name="Enter mobile number or email"
        )
        self.continueButton = page.get_by_role("button", name="Continue")
        self.passwordTextbox = page.get_by_role("textbox", name="Password")
        self.signInButton = page.get_by_role("button", name="Sign in")
        self.cartIcon = page.get_by_role(
            "link", name=re.compile(r"items? in cart", re.IGNORECASE)
        )

    @allure.step("Sign in to Amazon")
    def signIn(self, email: str, password: str) -> None:
        self.accountListsLink.click()
        self.emailTextbox.fill(email)
        self.continueButton.click()
        self.passwordTextbox.fill(password)
        self.signInButton.click()

    @allure.step("Validate cart icon visibility after sign in")
    def validateCartIconVisibility(self) -> None:
        expect(self.cartIcon).to_be_visible(timeout=20000)