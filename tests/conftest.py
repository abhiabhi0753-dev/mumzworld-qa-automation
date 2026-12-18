import os
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="function")
def web_page(request):
    """Creates a fresh browser context per test so tests stay completely independent."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()
        yield page

        # Auto-capture screenshot if a test fails
        rep_call = getattr(request.node, "rep_call", None)
        if rep_call and rep_call.failed:
            os.makedirs("reports/screenshots", exist_ok=True)
            page.screenshot(path=f"reports/screenshots/{request.node.name}.png")

        context.close()
        browser.close()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)

from appium import webdriver as appium_webdriver
from appium.options.android import UiAutomator2Options
from config.settings import Settings


@pytest.fixture(scope="function")
def mobile_driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.udid = Settings.ANDROID_UDID
    options.app_package = Settings.APP_PACKAGE
    options.app_activity = Settings.APP_ACTIVITY
    options.no_reset = True
    options.skip_server_installation = True
    options.set_capability("skipDeviceInitialization", True)
    options.new_command_timeout = 120
    options.uiautomator2_server_install_timeout = 60000

    driver = appium_webdriver.Remote(
        command_executor=Settings.APPIUM_SERVER_URL,
        options=options,
    )
    # Relaunch app before each test so every test starts cleanly on the Home screen
    driver.terminate_app(Settings.APP_PACKAGE)
    driver.activate_app(Settings.APP_PACKAGE)

    yield driver
    driver.quit()