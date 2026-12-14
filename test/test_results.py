from playwright.sync_api import Page, expect

from pages.home import Homepage
from pages.results import ResultsPage

# a = page.get_by_role("searchbox", name="Search Amazon.in")
def test_validateNavigationToTheResultsScreen(page: Page, applicationNavigation):
    homePageobj = Homepage(page)
    resultsObj = ResultsPage(page)

    homePageobj.fillTheDataInSearchBox("Iphone")
    homePageobj.clickOnGoBtn()    
    resultsObj.validateTheVisibilityOfResultText()


def test_validateTheResultsSideBar(page: Page, applicationNavigation, homePageobj) -> None:
    
    resultsObj = ResultsPage(page)
    homePageobj.fillTheDataInSearchBox("Samsung")
    homePageobj.clickOnGoBtn() 
    resultsObj.validateTheVisibilityOfPopularText()
    resultsObj.validateTheVisibilityOfbrandsText()
    resultsObj.validateTheVisibilityOfEligibilityOfFreeDelText()
