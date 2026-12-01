from pages.base_page import BasePage
from utils.logger import logger
class LoginPage(BasePage):
    def __init__(self,page):
        super().__init__(page)
        self.user_name = page.locator("#user-name")
        self.password = page.locator("#password")
        self.login_button = page.locator("#login-button")

    def login(self,username,password):
        logger.info("Entering username")
        self.fill(self.user_name,username)
        logger.info("Entering password")
        self.fill(self.password,password)
        logger.info("clicking on login button")
        self.login_button.click()