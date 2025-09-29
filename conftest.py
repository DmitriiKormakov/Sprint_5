import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data import Data
from generator import generate_email, generate_password
from locators import Locators


@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    driver.get(Data.MAIN_PAGE)
    yield driver
    driver.quit()


@pytest.fixture
def login(driver):
    driver.get(Data.REGISTRATION_PAGE)

    email = generate_email()
    password = generate_password()

    driver.find_element(*Locators.REG_NAME_FIELD).send_keys("Дмитрий Кормаков")
    driver.find_element(*Locators.REG_EMAIL_FIELD).send_keys(email)
    driver.find_element(*Locators.REG_PASSWORD_FIELD).send_keys(password)
    driver.find_element(*Locators.REG_SUBMIT_BUTTON).click()

    WebDriverWait(driver, 10).until(EC.url_to_be(Data.LOGIN_PAGE))
    driver.find_element(*Locators.LOGIN_EMAIL_FIELD).send_keys(email)
    driver.find_element(*Locators.LOGIN_PASSWORD_FIELD).send_keys(password)
    driver.find_element(*Locators.LOGIN_SUBMIT_BUTTON).click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(Locators.ORDER_BUTTON)
    )
