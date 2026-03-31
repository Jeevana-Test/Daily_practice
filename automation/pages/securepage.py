from automation.pages.basepage import BasePage
from playwright.sync_api import Page,expect

class SecurePage(BasePage):
    def __init__(self,page:Page):
        super().__init__(page)
        self.heading= page.locator(".example")
        self.logout=page.get_by_role("link",text="Logout") #href link

    def


