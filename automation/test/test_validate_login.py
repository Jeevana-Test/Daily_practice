from playwright.sync_api import Page,expect

def test_valid_login(page:Page):
    page.goto("https://the-internet.herokuapp.com/login")
    page.locator("#username").fill("tomsmith")
    page.locator("#password").fill("SuperSecretPassword!")
    page.get_by_role("button").click()
    expect(page).to_have_url("https://the-internet.herokuapp.com/secure")
    expect(page.get_by_text("You logged into a secure area!")).to_be_visible()

def test_invalid_login(page:Page):
    page.goto("https://the-internet.herokuapp.com/login")
    page.locator("#username").fill("wronguser")
    page.locator("#password").fill("wrongpassword")
    page.get_by_role("button").click()
    expect(page.get_by_text("Your username is invalid!")).to_be_visible()
    expect(page).to_have_url("https://the-internet.herokuapp.com/login")


