from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)
    page=browser.new_page()
    page.goto("https://uncodemy.com/")
    page.wait_for_timeout(3000)
    cat=page.locator('//span[@id="categoriesBtn"]')
    fsd=page.locator('//a[text()="Full-Stack-Development"]')
    ds=page.locator('//a[text()="Data Science"]')
    st=page.locator('(//a[text()="Software Testing"])[1]')
    ct=page.locator('//a[text()="Cloud Tools"]')
    dm=page.locator('(//a[text()="Digital Marketing"])[1]')
    jt=page.locator('//a[text()="Java Technology+"]')
    ns=page.locator('//a[text()="Network & Security"]')
    pl=page.locator('//a[text()="Programming Language"]')
    cad=page.locator('//a[text()="CAD Training"]')
    gd=page.locator('//a[text()="Graphic Designing"]')

    cat_list=[fsd,ds,st,ct,dm,jt,ns,pl,cad,gd]
    # for i in cat_list:
    #     cat.hover()
    #     i.hover()
    #     page.wait_for_timeout(2000)

    fsn=page.locator('(//a[@href="/course/full-stack-with-nodejs-training-course-in-noida"])[1]')
    psn=page.locator('(//a[@href="/course/python-full-stack-training-course-in-noida"])[1]')
    jfs=page.locator('(//a[@href="/course/java-full-stack-using-react-training-course-in-noida"])[1]')
    wd=page.locator('//a[href="/course/web-designing-training-course-in-noida"]')
    wdev=page.locator('//a[href="/course/web-development-training-course-in-noida"]')
    frontend=page.locator('//a[href="/course/frontend-development-training-course-in-noida"]')
    angular=page.locator('//a[href="/course/angular-training-course-in-noida"]')
    react=page.locator('//a[href="/course/react-js-training-course-in-noida"]')
    dsa=page.locator('//a[href="/course/web-designing-training-course-in-noida"]')
    mean=page.locator('//a[href="/course/mean-stack-development-training-course-in-noida"]')





    fullstack_list=[fsn,jfs,psn]
    for j in fullstack_list:
        cat.hover()
        page.wait_for_timeout(2000)
        fsd.hover()
        page.wait_for_timeout(2000)
        j.click()
        page.wait_for_timeout(2000)
        page.go_back()
