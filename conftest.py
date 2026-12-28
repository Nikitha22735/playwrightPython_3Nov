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


# @pytest.fixture(scope="session")
# def test_cookies():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         context = browser.new_context()
#         page = context.new_page()
#         page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
#         page.get_by_role("textbox", name="Username").click()
#         page.get_by_role("textbox", name="Username").fill("Admin")
#         page.get_by_role("textbox", name="Password").click()
#         page.get_by_role("textbox", name="Password").fill("admin123")
#         page.get_by_role("button", name="Login").click()
#         expect(page.get_by_role("heading", name="Dashboard")).to_be_visible()
#         context.storage_state(path='data\\cookies.json')


# @pytest.fixture()
# def page():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         context = browser.new_context(storage_state='data\\cookies.json')
#         page = context.new_page()
#         yield page

# @pytest.fixture()
# def pageNoCookies():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         context = browser.new_context()
#         page = context.new_page()
#         yield page