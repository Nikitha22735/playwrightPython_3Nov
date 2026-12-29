from playwright.sync_api import sync_playwright, expect, Page
import pytest
from PIL import Image, ImageChops

# @pytest.mark.adv
def test_dimensions():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(viewport={"width":1000,"height":200})
        page = context.new_page()
        page.goto("https://testautomationpractice.blogspot.com/")


# @pytest.mark.adv
def test_Mobilesdimensions():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(**p.devices["iPhone XR"])
        page = context.new_page()
        page.goto("https://testautomationpractice.blogspot.com/")


# @pytest.mark.adv
def test_geoLocations():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(geolocation={"latitude":36.78,"longitude":-119.42}, permissions=["geolocation"])
        page = context.new_page()
        page.goto("https://browserleaks.com/geo")
        page.wait_for_timeout(10000)


# @pytest.mark.adv
def test_networkMoking():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page2 = context.new_page()

        context2 = browser.new_context()
        page3 = context2.new_page()

        page.goto("https://testautomationpractice.blogspot.com/")
        context.set_offline(True)
        page.locator("//a[text()='Udemy Courses']").click()
        page.wait_for_timeout(10000)


# @pytest.mark.adv
def test_cookies():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        page.get_by_role("textbox", name="Username").click()
        page.get_by_role("textbox", name="Username").fill("Admin")
        page.get_by_role("textbox", name="Password").click()
        page.get_by_role("textbox", name="Password").fill("admin123")
        page.get_by_role("button", name="Login").click()
        expect(page.get_by_role("heading", name="Dashboard")).to_be_visible()
        context.storage_state(path='data\\cookies.json')


# @pytest.mark.adv
def test_loginWithCookies():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(storage_state='data\\cookies.json')
        page = context.new_page()
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")  
        page.wait_for_timeout(10000)

# @pytest.mark.adv
def test_screenshots():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            record_video_dir="data\\videos\\",
        )
        page = context.new_page()
        page.goto("https://www.facebook.com/")  
        page.wait_for_timeout(10000)
        # page.screenshot(path="data\\screenshots\\ss5.png")
        # expect("data\\screenshots\\ss5.png").to_have_screenshot("data\\screenshots\\ss6.png")
        # page.locator('//div[@aria-label="Log in"]').screenshot(path="data\\screenshots\\ss3.png")



@pytest.mark.adv
def test_screenshots(page: Page):
        page.goto("https://www.facebook.com/")  
        page.wait_for_timeout(10000)

# pip install pillow
# @pytest.mark.adv
def test_visualRegression():
    img1 = "data\\screenshots\\ss4.png"
    img2 = "data\\screenshots\\ss5.png"
    pixel1 = Image.open(img1)
    pixel2 = Image.open(img2)
    diffImage="diff1.png"

    diff = ImageChops.difference(pixel1,pixel2)
    diff.save(diffImage)
    assert diff.getbbox() is None



