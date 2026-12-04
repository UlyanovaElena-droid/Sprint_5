# test_constructor_navigation.py
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators import ConstructorTabLocators
from constants import BASE_URL

class TestConstructorNavigation:
    """Класс тестов для навигации по вкладкам конструктора бургеров."""

    def test_navigate_to_buns_tab(self, driver, wait):
        """Тест перехода на вкладку 'Булки'."""
        driver.get(BASE_URL)

        # 1. Находим вкладку
        buns_tab = wait.until(EC.visibility_of_element_located(ConstructorTabLocators.BUNS_TAB))
        # 2. Кликаем через JS (чтобы обойти оверлеи)
        driver.execute_script("arguments[0].click();", buns_tab)

        # 3. Проверяем появление заголовка, используя локатор из файла
        buns_header = wait.until(EC.visibility_of_element_located(ConstructorTabLocators.BUNS_HEADER))
        assert buns_header.is_displayed(), "Ошибка: Заголовок 'Булки' не отображается после перехода."


    def test_navigate_to_sauces_tab(self, driver, wait):
        """Тест перехода на вкладку 'Соусы'."""
        driver.get(BASE_URL)

        sauces_tab = wait.until(EC.visibility_of_element_located(ConstructorTabLocators.SAUCES_TAB))
        driver.execute_script("arguments[0].click();", sauces_tab)

        sauces_header = wait.until(EC.visibility_of_element_located(ConstructorTabLocators.SAUCES_HEADER))
        assert sauces_header.is_displayed(), "Ошибка: Заголовок 'Соусы' не отображается после перехода."

    def test_navigate_to_ingredients_tab(self, driver, wait):
        """Тест перехода на вкладку 'Начинки'."""
        driver.get(BASE_URL)

        ingredients_tab = wait.until(EC.visibility_of_element_located(ConstructorTabLocators.INGREDIENTS_TAB))
        driver.execute_script("arguments[0].click();", ingredients_tab)

        ingredients_header = wait.until(EC.visibility_of_element_located(ConstructorTabLocators.INGREDIENTS_HEADER))
        assert ingredients_header.is_displayed(), "Ошибка: Заголовок 'Начинки' не отображается после перехода."
