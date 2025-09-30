from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data import Data
from locators import Locators


class TestConstructor:
    """Тесты переключения разделов конструктора бургеров"""

    def test_switch_to_buns_section(self, driver):
        """Переключение на раздел 'Булки'"""
        driver.get(Data.MAIN_PAGE)

        driver.find_element(*Locators.SAUCES_CATEGORY).click()
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(Locators.SAUCES_CATEGORY)
        )

        driver.find_element(*Locators.BUNS_CATEGORY).click()
        active_section = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.ACTIVE_CATEGORY)
        )
        assert "Булки" in active_section.text

    def test_switch_to_sauces_section(self, driver):
        """Переключение на раздел 'Соусы'"""
        driver.get(Data.MAIN_PAGE)

        driver.find_element(*Locators.SAUCES_CATEGORY).click()
        active_section = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.ACTIVE_CATEGORY)
        )
        assert "Соусы" in active_section.text

    def test_switch_to_fillings_section(self, driver):
        """Переключение на раздел 'Начинки'"""
        driver.get(Data.MAIN_PAGE)

        driver.find_element(*Locators.TOPPINGS_CATEGORY).click()
        active_section = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.ACTIVE_CATEGORY)
        )
        assert "Начинки" in active_section.text
