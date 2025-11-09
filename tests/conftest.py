import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
import requests
from faker import Faker
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from config import BASE_URL, API_URL
from locators.main_page_locators import MainPageLocators
from locators.login_page_locators import LoginPageLocators
from locators.base_page_locators import BasePageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException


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
def open_main_page(driver):
    driver.get(BASE_URL)
    return driver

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
    driver.get(BASE_URL)

    driver.delete_all_cookies()
    driver.execute_script("window.localStorage.clear();")
    driver.execute_script("window.sessionStorage.clear();")

    wait = WebDriverWait(driver, 20)

    wait.until(EC.invisibility_of_element_located(BasePageLocators.MODAL_OVERLAY))

    login_button = wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON))
    ActionChains(driver).move_to_element(login_button).click().perform()

    email_input = wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT))
    email_input.send_keys("mezhov_25@gmail.com")

    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("123456")

    enter_button = wait.until(EC.element_to_be_clickable(LoginPageLocators.ENTER_ACCOUNT_BUTTON))
    ActionChains(driver).move_to_element(enter_button).click().perform()

    wait.until(EC.invisibility_of_element_located(BasePageLocators.MODAL_OVERLAY))

    for _ in range(3):
        try:
            account_button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable(MainPageLocators.ACCAUNT_BUTTON)
            )
            ActionChains(driver).move_to_element(account_button).click().perform()

            WebDriverWait(driver, 5).until(
                EC.invisibility_of_element_located(BasePageLocators.MODAL_OVERLAY)
            )

            if "/account" in driver.current_url:
                break
        except TimeoutException:
            print("Попытка клика по 'Личный кабинет' не удалась, пробуем ещё раз")
    else:
        raise Exception("Не удалось перейти в личный кабинет после 3 попыток")

    yield driver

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
