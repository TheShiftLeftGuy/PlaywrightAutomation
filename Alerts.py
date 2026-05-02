from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)
    page=browser.new_page()
    page.goto("https://demo.automationtesting.in/Alerts.html")
    page.wait_for_timeout(3000)
    button=page.locator('//button[@class="btn btn-danger"]')
    page.once("dialog",lambda dialog:dialog.accept())
    button.click()
    alert_okcancel=page.locator('//a[@href="#CancelTab"]')
    alert_okcancel.click()
    button_confirm=page.locator('//button[@class="btn btn-primary"]')
    #page.once("dialog",lambda dialog:dialog.accept())
    page.once("dialog",lambda dialog:dialog.dismiss())
    button_confirm.click()
    alert_with_textbox=page.locator('//a[@href="#Textbox"]')
    
    alert_with_textbox.click()
    button_alert_textbox=page.locator('//button[@onclick="promptbox()"]')
    page.once("dialog",lambda dialog:dialog.accept("Soumesh"))
    button_alert_textbox.click()
    page.wait_for_timeout(5000)


   