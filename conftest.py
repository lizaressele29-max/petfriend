import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions


def pytest_addoption(parser):
    parser.addoption("--headed", action="store_true", default=False, help="Run browser with visible UI.")
    parser.addoption(
        "--base-url",
        action="store",
        default=os.getenv("PETFRIENDS_BASE_URL", "https://petfriends.skillfactory.ru"),
        help="PetFriends base URL.",
    )


@pytest.fixture()
def credentials():
    return {
        "email": os.getenv("PETFRIENDS_EMAIL", "vasya@mail.com"),
        "password": os.getenv("PETFRIENDS_PASSWORD", "12345"),
    }


@pytest.fixture()
def browser(request):
    options = ChromeOptions()
    if not request.config.getoption("--headed"):
        options.add_argument("--headless=chrome")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-software-rasterizer")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


@pytest.fixture()
def base_url(request):
    return request.config.getoption("--base-url")
