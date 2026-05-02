
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)
    page=browser.new_page()
    # page.goto("https://www.iplt20.com/")
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.wait_for_timeout(5000)
    page.locator('//input[@name="username"]').fill("Admin")
    page.locator('//input[@name="password"]').fill("admin123")
    page.locator('//button[@type="submit"]').click()
    # page.locator('//input[@placeholder="Username"]').fill("Admin")
    # page.locator('//input[@placeholder="Password"]').fill("admin123")
    # page.locator('//button[@type="submit"]').click()
    page.wait_for_timeout(5000)
