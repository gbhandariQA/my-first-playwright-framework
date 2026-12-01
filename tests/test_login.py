import pytest

from pages.login_page import LoginPage
from playwright.sync_api import expect
from utils.config import BASE_URL
from utils.test_data import VALID_USERNAME, VALID_PASSWORD , INVALID_PASSWORD
from utils.logger import logger


@pytest.mark.smoke
def test_valid_login(page):
    logger.info("Starting valid login test")
    login_page = LoginPage(page)
    login_page.navigate(BASE_URL)
    login_page.login(VALID_USERNAME, VALID_PASSWORD)
    logger.info("Login action completed")
    #assert page.url.endswith("inventory.html")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.locator(".title")).to_have_text("Products")
    #expect(page.locator(".title")).to_have_text("Products123") --- this was added to test deliberately fail a test so to validate screenshot functionality

# IMP: to run selective test we will use pytest -m testname ex: pytest -m smoke so this will run only
#valid loin test

@pytest.mark.regression
def test_invalid_login(page):
    login_page = LoginPage(page)
    login_page.navigate(BASE_URL)
    login_page.login(VALID_USERNAME, INVALID_PASSWORD)

    error_message = page.locator("[data-test='error']")
    expect(error_message).to_be_visible()
    expect(error_message).to_contain_text("Username and password do not match")