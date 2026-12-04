# test_login.py
from selenium.webdriver.support import expected_conditions as EC
from locators import LoginPageLocators
from constants import BASE_URL, PATH_REGISTER, PATH_FORGOT_PASSWORD

LOGIN_EMAIL = "Elena_Ulyanova_59_555@ya.ru" 
LOGIN_PASSWORD = "123654"  


# Вход по кнопке «Войти в аккаунт» на главной.
def test_login_from_main_page(driver, wait):
    driver.get(BASE_URL)
    
    btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.MAIN_LOGIN_BUTTON))
    btn.click()

    email_input = wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT))
    password_input = wait.until(EC.visibility_of_element_located(LoginPageLocators.PASSWORD_INPUT))
    
    email_input.send_keys(LOGIN_EMAIL)
    password_input.send_keys(LOGIN_PASSWORD)


    submit_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.LOGIN_FORM_SUBMIT_BUTTON))
    submit_btn.click()

    place_order_btn = wait.until(EC.visibility_of_element_located(LoginPageLocators.PLACE_ORDER_BUTTON))
    assert place_order_btn.is_displayed(), "Ошибка: Кнопка 'Оформить заказ' не отображается после входа."
    assert "/login" not in driver.current_url.lower(), f"Ошибка: Ожидался выход со страницы входа, но URL: {driver.current_url}"


# Вход через кнопку «Личный кабинет»
def test_login_from_profile_link(driver, wait):
    driver.get(BASE_URL)

    profile_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.PROFILE_LINK))
    profile_btn.click()

    email_input = wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT))
    password_input = wait.until(EC.visibility_of_element_located(LoginPageLocators.PASSWORD_INPUT))
        
    email_input.send_keys(LOGIN_EMAIL)
    password_input.send_keys(LOGIN_PASSWORD)


    submit_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.LOGIN_FORM_SUBMIT_BUTTON))
    submit_btn.click()

    place_order_btn = wait.until(EC.visibility_of_element_located(LoginPageLocators.PLACE_ORDER_BUTTON))
    assert place_order_btn.is_displayed(), "Ошибка: Кнопка 'Оформить заказ' не отображается после входа."
    assert "/login" not in driver.current_url.lower(), f"Ошибка: Ожидался выход со страницы входа, но URL: {driver.current_url}"


def test_login_from_forgot_password_form(driver, wait):
    """Вход через кнопку в форме восстановления пароля (через Личный кабинет)."""
    driver.get(BASE_URL + PATH_FORGOT_PASSWORD)
    
    # Шаг 1: Кликаем ссылку «Войти» внутри формы восстановления
    login_link = wait.until(EC.element_to_be_clickable(LoginPageLocators.LOGIN_FROM_FORGOT_LINK))
    login_link.click()

    # Шаг 2: Заполняем форму входа
    email_input = wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT))
    password_input = wait.until(EC.visibility_of_element_located(LoginPageLocators.PASSWORD_INPUT))

    email_input.send_keys(LOGIN_EMAIL)
    password_input.send_keys(LOGIN_PASSWORD)

    # Шаг 3: Отправляем форму
    submit_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.LOGIN_FORM_SUBMIT_BUTTON))
    submit_btn.click()

    # Шаг 4: Проверка успеха
    place_order_btn = wait.until(EC.visibility_of_element_located(LoginPageLocators.PLACE_ORDER_BUTTON))
    assert place_order_btn.is_displayed(), "Ошибка: Кнопка 'Оформить заказ' не отображается после входа."
    assert "/login" not in driver.current_url.lower(), f"Ошибка: Ожидался выход со страницы входа, но URL: {driver.current_url}"


def test_login_from_register_form(driver, wait):
    """Вход через кнопку «Войти» в форме регистрации."""

    # 1. Открываем главную страницу
    driver.get(BASE_URL + PATH_REGISTER)

    # 6. Ищем ссылку «Войти» внутри формы регистрации
    login_link = wait.until(EC.element_to_be_clickable(LoginPageLocators.LOGIN_FROM_REG_LINK))
    login_link.click()


    # 8. Заполняем форму входа
    email_input = wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT))
    password_input = wait.until(EC.visibility_of_element_located(LoginPageLocators.PASSWORD_INPUT))

    email_input.send_keys(LOGIN_EMAIL)
    password_input.send_keys(LOGIN_PASSWORD)


    submit_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.LOGIN_FORM_SUBMIT_BUTTON))
    submit_btn.click()

    # 9. Проверка успеха
    place_order_btn = wait.until(EC.visibility_of_element_located(LoginPageLocators.PLACE_ORDER_BUTTON))
    assert place_order_btn.is_displayed(), "Ошибка: Кнопка 'Оформить заказ' не отображается после входа."
    assert "/login" not in driver.current_url.lower(), f"Ошибка: Ожидался выход со страницы входа, но URL: {driver.current_url}"
