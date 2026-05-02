from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)
    page=browser.new_page()
    page.goto("https://demo.automationtesting.in/Register.html")
    page.wait_for_timeout(5000)

    page.locator('//input[@placeholder="First Name"]').fill("Soumesh")
    page.locator('//input[@placeholder="Last Name"]').fill("Raha")
    page.locator('//textarea[@ng-model="Adress"]').fill("Bangalore")
    page.locator('//input[@ng-model="EmailAdress"]').fill("rahasoumesh@gmail.com")
    page.locator('//input[@ng-model="Phone"]').fill("9998887770")
    page.locator('//input[@value="Male"]').click()
    page.locator('//input[@value="Cricket"]').click()
    page.locator('//input[@ng-model="Password"]').fill("tiger123")
    page.locator('//input[@ng-model="CPassword"]').fill("tiger123")
    page.wait_for_timeout(10000)