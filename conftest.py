import pytest
from pages.home import Homepage
from pages.results import ResultsPage
@pytest.fixture()
def applicationNavigation(page):
    page.goto("https://www.amazon.in/")

@pytest.fixture()
def homePageobj(page):
    obj1 = Homepage(page)
    return obj1