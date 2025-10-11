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

    
    
    email.fill('fadhil@gmail.com')
    
    expect(email).to_have_value('fadhil@gmail.com')
    password.fill('test1234')
    btn_submit.click()
    expect(page.get_by_text("Welcome,")).to_be_visible(timeout=10000)
    expect(page.get_by_text("fadhil@gmail.com")).to_be_visible(timeout=10000)
    page.wait_for_timeout(3000)



    page.close()