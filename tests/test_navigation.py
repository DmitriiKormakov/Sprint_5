from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data import Data
from locators import Locators


class TestNavigation:
    """Тесты навигации по страницам Stellar Burgers"""

    def test_go_to_personal_account_from_main(self, driver):
        """Переход в личный кабинет с главной (без авторизации)"""
        driver.get(Data.MAIN_PAGE)
        driver.find_element(*Locators.HEADER_PROFILE_LINK).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(Data.LOGIN_PAGE))
        assert driver.current_url == Data.LOGIN_PAGE

    def test_go_to_personal_account_after_login(self, driver, login):
        """Переход в личный кабинет после авторизации"""
        driver.find_element(*Locators.HEADER_PROFILE_LINK).click()

        WebDriverWait(driver, 10).until(EC.url_to_be(Data.PROFILE_PAGE))
        assert driver.current_url == Data.PROFILE_PAGE

    def test_go_to_constructor_from_profile(self, driver, login):
        """Переход из личного кабинета в конструктор через кнопку"""
        driver.find_element(*Locators.HEADER_PROFILE_LINK).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(Data.PROFILE_PAGE))

        driver.find_element(*Locators.HEADER_CONSTRUCTOR).click()
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.ORDER_BUTTON)
        )
        assert driver.find_element(*Locators.ORDER_BUTTON).is_displayed()

    def test_go_to_constructor_via_logo(self, driver, login):
        """Переход из личного кабинета в конструктор через логотип"""
        driver.find_element(*Locators.HEADER_PROFILE_LINK).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(Data.PROFILE_PAGE))

        driver.find_element(*Locators.HEADER_LOGO).click()
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.ORDER_BUTTON)
        )
        assert driver.find_element(*Locators.ORDER_BUTTON).is_displayed()

    def test_logout_from_account(self, driver, login):
        """Выход из аккаунта"""
        driver.find_element(*Locators.HEADER_PROFILE_LINK).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(Data.PROFILE_PAGE))

        driver.find_element(*Locators.LOGOUT_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(Data.LOGIN_PAGE))
        assert driver.current_url == Data.LOGIN_PAGE
