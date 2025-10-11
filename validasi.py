from playwright.sync_api import sync_playwright, expect


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://testapp.idejongkok.com/")
    print(page.title())
    email = page.locator('//*[@id="email"]')
    password = page.locator('//*[@id="password"]')
    btn_submit = page.locator('button[type="submit"]')
    invalid_creds = page.locator("//p[contains(text(),'Invalid login credentials')]")
    welcome_text = page.locator("//span[contains(text(),'Welcome,')]")


# email kosong
    expect(btn_submit).to_be_visible()
    btn_submit.click()
    validation_email = email.evaluate("element => element.validationMessage")
    print(validation_email)
    page.wait_for_timeout(1000)

# email invalid
    
    email.fill('test')
    validation_email = email.evaluate("element => element.validationMessage")
    page.wait_for_timeout(1000)
    print(validation_email)
    

#  password kosong
    email.clear()
    email.fill('fadhil@gmail.com')
    btn_submit.click()
    validation_email = email.evaluate("element => element.validationMessage")
    page.wait_for_timeout(1000)
    print(validation_email) 


# password invalid
    password.fill('salahlagi')
    btn_submit.click()    
    page.wait_for_timeout(1000)
    expect(invalid_creds).to_be_visible()
    print("login invalid sob =>",invalid_creds.inner_text())

# login valid
    password.clear()
    password.fill('test1234')
    btn_submit.click()
    expect(welcome_text).to_be_visible()
    print(welcome_text.inner_text())
    page.wait_for_timeout(1000)
                  