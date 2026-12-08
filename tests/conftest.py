"""Pytest fixtures and screenshots of failed browser checks."""
import os
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    setattr(item, "rep_" + call.when, outcome.get_result())


@pytest.fixture
def base_url():
    return os.environ.get("BASE_URL", "http://localhost:8080")


@pytest.fixture
def browser(request):
    opts = Options()
    if os.environ.get("HEADLESS", "1") != "0":
        opts.add_argument("--headless=new")
    opts.add_argument("--window-size=1440,1000")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=opts)
    try:
        yield driver
    finally:
        if getattr(request.node, "rep_call", None) and request.node.rep_call.failed:
            folder = Path("artifacts/screenshots")
            folder.mkdir(parents=True, exist_ok=True)
            driver.save_screenshot(str(folder / (request.node.name + ".png")))
        driver.quit()
