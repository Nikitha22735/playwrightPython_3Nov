class Homepage:
    # a= page.get_by_role("searchbox", name="Search Amazon.in")
    def __init__(self, page):
        self.searchBox= page.get_by_role("searchbox", name="Search Amazon.in")
        self.goBtn = page.get_by_role("button", name="Go", exact=True)


    def fillTheDataInSearchBox(self):
        self.searchBox.fill("iphone")

    def clickOnGoBtn(self):
        self.goBtn.click()