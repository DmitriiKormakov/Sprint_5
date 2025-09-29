from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data import Data
from locators import Locators
from generator import generate_email, generate_password, generate_name


class TestRegistration:
    """Тесты регистрации нового пользователя"""

    def test_successful_registration(self, driver):
        """Успешная регистрация с валидными данными"""
        driver.get(Data.REGISTRATION_PAGE)
        driver.find_element(*Locators.REG_NAME_FIELD).send_keys(generate_name())
        driver.find_element(*Locators.REG_EMAIL_FIELD).send_keys(generate_email())
        driver.find_element(*Locators.REG_PASSWORD_FIELD).send_keys(generate_password())
        driver.find_element(*Locators.REG_SUBMIT_BUTTON).click()

        WebDriverWait(driver, 10).until(EC.url_to_be(Data.LOGIN_PAGE))
        assert driver.current_url == Data.LOGIN_PAGE

    def test_registration_invalid_password(self, driver):
        """Ошибка при регистрации с некорректным паролем"""
        driver.get(Data.REGISTRATION_PAGE)

        driver.find_element(*Locators.REG_NAME_FIELD).send_keys(generate_name())
        driver.find_element(*Locators.REG_EMAIL_FIELD).send_keys(generate_email())
        driver.find_element(*Locators.REG_PASSWORD_FIELD).send_keys(
            "12345"
        )  # 5 символов
        driver.find_element(*Locators.REG_SUBMIT_BUTTON).click()

        error_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.PASSWORD_ERROR_MESSAGE)
        )
        assert "Некорректный пароль" in error_element.text
