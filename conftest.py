import allure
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

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    status = outcome.get_result()
    if status.failed:
        page = item.funcargs.get("page")

        if page:
            screenshot = page.screenshot()
            allure.attach(
                screenshot,
                name="Error Screen",
                attachment_type=allure.attachment_type.PNG
            )