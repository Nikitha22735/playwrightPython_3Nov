import re

import allure
from playwright.sync_api import Page, expect


class ResultsPage:
    def __init__(self, page):
        self.resultsHeader = page.get_by_role("heading", name="Results", exact=True)
        self.popularText = page.get_by_text("Popular Shopping Ideas")
        self.eligibilityOfFreeDelText = page.get_by_text("Eligible for Free Delivery")
        self.brandstext = page.get_by_text("Brands", exact=True)
        self.iphoneResult = page.locator(
           '(//div[@data-cy="title-recipe"]/a)[1]'
        )

    @allure.step("validateTheVisibilityOfResultText")
    def validateTheVisibilityOfResultText(self):
        expect(self.resultsHeader).to_be_visible(timeout=20000)

    @allure.step("validateTheVisibilityOfPopularText")
    def validateTheVisibilityOfPopularText(self):
        expect(self.popularText).to_be_visible(timeout=20000)

    @allure.step("validateTheVisibilityOfEligibilityOfFreeDelText")
    def validateTheVisibilityOfEligibilityOfFreeDelText(self):
        expect(self.eligibilityOfFreeDelText).to_be_visible(timeout=20000)

    @allure.step("validateTheVisibilityOfbrandsText")
    def validateTheVisibilityOfbrandsText(self):
        expect(self.brandstext).to_be_visible(timeout=20000)

    @allure.step("selectFirstIphoneResult")
    def selectFirstIphoneResult(self):
        expect(self.iphoneResult).to_be_visible(timeout=20000)
        self.iphoneResult.click()