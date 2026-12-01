from idlelib import browser

import pytest
from playwright.sync_api import sync_playwright

# @pytest.fixture
# def page():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         page = browser.new_page()
#         yield page
#         page.wait_for_timeout(5000)
#         browser.close()
import pytest
from playwright.sync_api import sync_playwright
import os


@pytest.fixture
def browser():
    with sync_playwright() as p:
        #browser = p.chromium.launch(headless=False)


        headless = os.getenv("CI") == "true"

        browser = p.chromium.launch(headless=headless)
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    page = browser.new_page()
    yield page

    page.wait_for_timeout(5000)
    page.close()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")

        if page:
            os.makedirs("screenshots", exist_ok=True)
            screenshot_path = f"screenshots/{item.name}.png"
            page.screenshot(path=screenshot_path)