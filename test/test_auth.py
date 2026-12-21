import os

import pytest
from playwright.sync_api import Page

from pages.auth import AuthPage
from utils.dataHandling import jsonHandling


def test_sign_in(page: Page, applicationNavigation) -> None:
    creds = jsonHandling('data\\creds.json')
    email =creds["positiveCreds"]["username"]
    password = "Welcome@04"

    authPage = AuthPage(page)
    authPage.signIn(email, password)
    authPage.validateCartIconVisibility()