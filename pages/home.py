import allure
from playwright.sync_api import Page, expect

class Homepage:
    # a= page.get_by_role("searchbox", name="Search Amazon.in")
    def __init__(self, page):
        self.searchBox= page.get_by_role("searchbox", name="Search Amazon.in")
        self.goBtn = page.get_by_role("button", name="Go", exact=True)
        self.amazonLogo = page.get_by_role("link", name="Amazon.in")
        self.cartIcon = page.get_by_role("link", name="items in cart")

    @allure.step("fillTheDataInSearchBox")
    def fillTheDataInSearchBox(self, product):
        self.searchBox.fill(product)

    @allure.step("clickOnGoBtn")
    def clickOnGoBtn(self):
        self.searchBox.press("Enter")

    @allure.step("clickOnCartIcon")
    def clickOnCartIcon(self):
        self.cartIcon.click()

    @allure.step("fillTheDataInSearchBox")
    def validateAmazonLogo(self):
        expect(self.amazonLogo).to_be_visible(timeout=20000)

    @allure.step("validateSerachBoxVisibility")
    def validateSerachBoxVisibility(self):
        expect(self.searchBox).not_to_be_visible(timeout=20000)

    @allure.step("validateCartIconVisibility")
    def validateCartIconVisibility(self):
        expect(self.cartIcon).to_be_visible(timeout=20000)