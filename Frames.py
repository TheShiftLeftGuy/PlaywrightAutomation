from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)
    page=browser.new_page()
    page.goto("https://www.globalsqa.com/demo-site/draganddrop/#google_vignette")
    
    page.wait_for_timeout(3000)
    frame=page.frame_locator('(//iframe[@class="demo-frame"])[1]') #instead of locator we have to use frame_locator method

    img1=frame.locator('//img[@alt="The peaks of High Tatras"]') # instead of page.locator we have to use frame(the variable which i created)
    img2=frame.locator('//img[@alt="The chalet at the Green mountain lake"]')
    img3=frame.locator('//img[@alt="Planning the ascent"]')
    img4=frame.locator('//img[@alt="On top of Kozi kopka"]')
    trasharea=frame.locator('//div[@id="trash"]')
    
    imagelist=[img1,img2,img3,img4]
    for i in imagelist:
        i.drag_to(trasharea) #drag_to is used to drag and drop
    page.wait_for_timeout(5000)