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
    page.locator('//input[@ng-model="Phone"]').fill("9874986510")
    page.locator('//input[@value="Male"]').click()
    page.locator('//input[@value="Cricket"]').click()
    page.locator('//input[@ng-model="Password"]').fill("tiger123")
    page.locator('//input[@ng-model="CPassword"]').fill("tiger123")
    # page.wait_for_timeout(10000)


    #Multi Select Dropdwon
    languages=page.locator('//div[@id="msdd"]')
    languages.click()
    bulgarian=page.locator('//a[text()="Bulgarian"]')
    english=page.locator('//a[text()="English"]')
    hindi=page.locator('//a[text()="Hindi"]')
    languagelist=[bulgarian,english,hindi]
    for i in languagelist:
        i.click()
    page.locator('//label[text()="Skills"]').click()

    #File Upload
    button_choose_file='//input[@id="imagesrc"]'
    page.set_input_files(button_choose_file,"C://Users//soume//Downloads//sample-text-only-pdf-a4-size.pdf")
    



    # #Dropdown with Select Tagname
    skills=page.locator('//select[@id="Skills"]')
    skills.select_option("APIs") #select_option is used to select the value from the dropdown
    dobyear=page.locator('//select[@id="yearbox"]')
    dobyear.select_option("1989")
    dobmonth=page.locator('//select[@placeholder="Month"]')
    dobmonth.select_option("October")
    dobday=page.locator('//select[@placeholder="Day"]')
    dobday.select_option("4")
    selectcountry=page.locator('//span[@role="combobox"]')
    selectcountry.click()

    #Dropdown with Search Bar
    countrysearchbar=page.locator('//input[@type="search"]')
    countrysearchbar.type("india")
    countrysearchbar.press("Enter")


    #Screenshot
    page.screenshot(path="file.png") 
    #if you want to store in specific path then mention the full path
    page.screenshot(path="D://Python classes//Automated Screenshots//file.png")
    


    page.wait_for_timeout(5000)