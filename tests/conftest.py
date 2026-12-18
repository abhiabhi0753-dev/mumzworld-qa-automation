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