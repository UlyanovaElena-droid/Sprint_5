import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators import LoginPageLocators
from data import get_fixed_credentials


@pytest.fixture
def driver():
    options = Options()
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, 30) 

def _login_user(driver, wait):
    """Внутренняя функция для авторизации."""
    driver.get("https://stellarburgers.education-services.ru/")
    
    # Клик по кнопке "Войти в аккаунт"
    login_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.MAIN_LOGIN_BUTTON))
    login_btn.click()

    email, password = get_fixed_credentials()
    
    email_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), 'Email')]/following-sibling::input[1]")))
    password_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), 'Пароль')]/following-sibling::input[1]")))

    email_input.send_keys(email)
    password_input.send_keys(password)

    # Клик по кнопке отправки
    submit_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.LOGIN_FORM_SUBMIT_BUTTON))
    submit_btn.click()

    # Ждём подтверждения входа (кнопка "Оформить заказ")
    wait.until(EC.visibility_of_element_located(LoginPageLocators.PLACE_ORDER_BUTTON))


# 4. Фикстура для авторизованного пользователя
@pytest.fixture(scope="function")
def authorized_driver(driver, wait):
    _login_user(driver, wait)
    yield driver