import pytest

@pytest.fixture()
def applicationNavigation(page):
    page.goto("https://www.amazon.in/")