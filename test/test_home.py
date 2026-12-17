import pytest
from playwright.sync_api import Page, expect

from pages.home import Homepage

@pytest.mark.smoke
def test_homeUI(page: Page, applicationNavigation):
    page.wait_for_timeout(5000)
    expect(page).to_have_title('Online Shopping site in India: Shop Online for Mobiles, Books, Watches, Shoes and More - Amazon.in')

def test_validateHomeScreenElements(page: Page, applicationNavigation) -> None:
    homePageObj = Homepage(page)
    homePageObj.validateAmazonLogo()
    page.wait_for_timeout(5000)
    homePageObj.validateSerachBoxVisibility()
    homePageObj.validateCartIconVisibility()