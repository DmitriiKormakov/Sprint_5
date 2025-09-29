from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data import Data
from locators import Locators


class TestLogin:
    """Тесты авторизации в системе Stellar Burgers"""

    def test_login_from_main_button(self, driver):
        """Вход через кнопку 'Войти в аккаунт' на главной странице"""
        driver.get(Data.MAIN_PAGE)
        driver.find_element(*Locators.MAIN_LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(EC.url_to_be(Data.LOGIN_PAGE))
        assert driver.current_url == Data.LOGIN_PAGE
        assert driver.find_element(*Locators.LOGIN_TITLE).is_displayed()

    def test_login_from_personal_account(self, driver):
        """Вход через кнопку 'Личный кабинет' в шапке сайта"""
        driver.get(Data.MAIN_PAGE)
        driver.find_element(*Locators.HEADER_PROFILE_LINK).click()

        WebDriverWait(driver, 10).until(EC.url_to_be(Data.LOGIN_PAGE))
        assert driver.current_url == Data.LOGIN_PAGE

    def test_login_from_registration_form(self, driver):
        """Вход через ссылку 'Войти' на странице регистрации"""
        driver.get(Data.REGISTRATION_PAGE)
        driver.find_element(*Locators.REG_LOGIN_LINK).click()

        WebDriverWait(driver, 10).until(EC.url_to_be(Data.LOGIN_PAGE))
        assert driver.current_url == Data.LOGIN_PAGE

    def test_login_from_password_recovery(self, driver):
        """Вход через ссылку 'Войти' на странице восстановления пароля"""
        driver.get(Data.FORGOT_PASSWORD_PAGE)
        driver.find_element(*Locators.RECOVERY_LOGIN_LINK).click()

        WebDriverWait(driver, 10).until(EC.url_to_be(Data.LOGIN_PAGE))
        assert driver.current_url == Data.LOGIN_PAGE
