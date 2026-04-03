from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto('http://localhost:3000')
    page.wait_for_selector('.research-input')
    page.screenshot(path='/home/jules/verification/screenshots/research-input.png')
    browser.close()
