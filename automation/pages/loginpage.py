from playwright.sync_api import Page,expect
from automation.pages.basepage import BasePage
class LoginPage(BasePage):
    def __init__(self,page:Page):
        super().__init__(page)
        self.username=page.locator("#username")
        self.password=page.locator("#password")
        self.submit=page.get_by_role("button")
        self.url="https://the-internet.herokuapp.com/login"

    def navigate(self):
         self.page.goto(self.url)
    def login(self,username,password):
        self.username.fill(username)
        self.password.fill(password)
        self.submit.click()
    def get_error_message(self):
        return self.page.get_by_text("Your username is invalid!")

    def success_message(self):
        return self.page.get_by_text("You logged into a secure area!")
