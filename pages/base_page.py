from playwright.sync_api import Page
from utils.logger import logger

class BasePage(Page):
    def __init__(self, page:Page):
        self.page = page

    def navigate(self,url):
        logger.info(f"Navigating to URL: {url}")
        self.page.goto(url)

    def click(self,locator):
        logger.info(f"Clicking element: {locator}")
        locator.click()

    def fill(self,locator,value):
        logger.info(f"Filling element: {locator}")
        locator.fill(value)