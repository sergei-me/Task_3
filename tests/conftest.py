import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
import requests
from faker import Faker
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from config import API_URL
from pages.main_page import MainPage
from pages.login_page import LoginPage


fake = Faker()


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser = request.param

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        service = FirefoxService(r"C:\Driver\geckodriver-v0.34.0-win64\geckodriver.exe")
        driver = webdriver.Firefox(service=service, options=options)
        driver.maximize_window()

        driver.execute_script("window.focus();")

    yield driver
    driver.quit()

@pytest.fixture
def main_page(driver):
    return MainPage(driver)

@pytest.fixture
def login_page(driver):
    return LoginPage(driver)

@pytest.fixture
def forgot_password_page(driver):
    main = MainPage(driver)
    main.open()
    login = main.click_login_button()
    forgot = login.click_forgot_password()
    return forgot

@pytest.fixture
def create_user_api():
    email = fake.email()
    password = "123456"
    name = fake.first_name()

    payload = {
        "email": email,
        "password": password,
        "name": name
    }

    r = requests.post(f"{API_URL}auth/register", json=payload)
    data = r.json()
    token = data.get("accessToken")

    yield email, password, token

    if token:
        requests.delete(
            f"{API_URL}auth/user",
            headers={"Authorization": token}
        )


@pytest.fixture
def login_user(driver):
    main = MainPage(driver)
    main.open()
    login = main.click_login_button()
    login.login("mezhov_25@gmail.com", "123456")

    return driver


@pytest.fixture
def create_order_api(create_user_api):
    email, password, token = create_user_api

    r = requests.get(f"{API_URL}ingredients")
    r.raise_for_status()
    ingredients_data = r.json()["data"]

    ingredient_ids = [ingredients_data[0]["_id"], ingredients_data[1]["_id"]]

    payload = {"ingredients": ingredient_ids}

    headers = {"Authorization": token}
    r = requests.post(f"{API_URL}orders", json=payload, headers=headers)
    r.raise_for_status()
    return r.json()
