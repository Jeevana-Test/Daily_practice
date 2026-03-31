from playwright.sync_api import Page,expect
from automation.pages.loginpage import LoginPage

def test_login(page:Page):
    login=LoginPage(page)
    login.navigate()
    login.login("tomsmith","SuperSecretPassword!")
    expect(page).to_have_url("https://the-internet.herokuapp.com/secure")
    expect(login.success_message()).to_be_visible()

def test_invalid_login(page:Page):
    login=LoginPage(page)
    login.navigate()
    login.login("wronguser", "wrongpassword")
    expect(login.get_error_message()).to_be_visible()
    expect(page).to_have_url("https://the-internet.herokuapp.com/login")