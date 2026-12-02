from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators import ConstructorTabLocators

# Тест перехода на вкладку 'Булки'
def test_navigate_to_buns_tab(driver, wait):
    driver.get("https://stellarburgers.education-services.ru/")

    buns_tab = wait.until(EC.visibility_of_element_located(ConstructorTabLocators.BUNS_TAB))
    buns_tab.click()

    wait.until(EC.visibility_of_element_located((By.XPATH, "//h2[contains(text(), 'Булки')]")))

# Тест перехода на вкладку 'Соусы'
def test_navigate_to_sauces_tab(driver, wait):
    driver.get("https://stellarburgers.education-services.ru/")

    sauces_tab = wait.until(EC.visibility_of_element_located(ConstructorTabLocators.SAUCES_TAB))
    sauces_tab.click()

    wait.until(EC.visibility_of_element_located((By.XPATH, "//h2[contains(text(), 'Соусы')]")))


# Тест перехода на вкладку 'Начинки'
def test_navigate_to_ingredients_tab(driver, wait):
    driver.get("https://stellarburgers.education-services.ru/")

    ingredients_tab = wait.until(EC.visibility_of_element_located(ConstructorTabLocators.INGREDIENTS_TAB))
    ingredients_tab.click()
    
    wait.until(EC.visibility_of_element_located((By.XPATH, "//h2[contains(text(), 'Начинки')]")))
