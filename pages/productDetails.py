import allure
from playwright.sync_api import Page, expect


class ProductDetailsPage:
    def __init__(self, page: Page):
        self.productTitle = page.get_by_role("heading", level=1).first
        self.addToCartButton = page.locator('(//input[@id="add-to-cart-button"])[2]')

    @allure.step("getProductTitle")
    def getProductTitle(self) -> str:
        expect(self.productTitle).to_be_visible(timeout=20000)
        return self.productTitle.inner_text().strip()

    @allure.step("addProductToCart")
    def addProductToCart(self) -> None:
        self.addToCartButton.click()
