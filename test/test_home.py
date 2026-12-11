import pytest
from playwright.sync_api import Page, expect

@pytest.mark.smoke
def test_homeUI(page: Page, applicationNavigation):
    page.wait_for_timeout(5000)
    expect(page).to_have_title('Online Shopping site in India: Shop Online for Mobiles, Books, Watches, Shoes and More - Amazon.in')

def test_validateHomeScreenElements(page: Page, applicationNavigation) -> None:
    expect(page.get_by_role("link", name="Amazon.in")).to_be_visible(timeout=20000)
    expect(page.get_by_role("searchbox", name="Search Amazon.in")).to_be_visible()
    expect(page.get_by_role("link", name="items in cart")).to_be_visible()