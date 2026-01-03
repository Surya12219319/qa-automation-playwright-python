from playwright.sync_api import sync_playwright
import time

def test_valid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()
        page.goto("https://www.saucedemo.com/")
        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")

        time.sleep(5)  # keeps browser open for 5 seconds

        assert "inventory" in page.url
        browser.close()
