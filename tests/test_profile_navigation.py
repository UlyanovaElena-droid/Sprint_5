# test_profile_navigation.py
from selenium.webdriver.support import expected_conditions as EC
from locators import LoginPageLocators
from constants import BASE_URL, PATH_LOGIN, PATH_PROFILE, PATH_CONSTRUCTOR

LOGIN_EMAIL = "Elena_Ulyanova_59_555@ya.ru" 
LOGIN_PASSWORD = "123654"  


# Переход в личный кабинет по клику на кнопку «Личный кабинет»
def test_profile_link_transition(driver, wait):

    driver.get(BASE_URL)

    profile_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.PROFILE_LINK))
    profile_btn.click()

    wait.until(EC.url_contains(PATH_LOGIN)) 
    assert PATH_LOGIN in driver.current_url, f"Ошибка: ожидался URL с '{PATH_LOGIN}', но текущий URL: {driver.current_url}"

# Переход из личного кабинета в конструктор по клику на «Конструктор»
def test_transition_from_profile_to_constructor(driver, wait):

    driver.get(BASE_URL + PATH_LOGIN)

    constructor_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.CONSTRUCTOR_LINK))
    constructor_btn.click()

    wait.until(EC.url_contains(BASE_URL + PATH_CONSTRUCTOR)) 

    wait.until(EC.visibility_of_element_located(LoginPageLocators.MAIN_LOGIN_BUTTON)) 
    assert BASE_URL + PATH_CONSTRUCTOR in driver.current_url, f"Ошибка: ожидался URL '{BASE_URL + PATH_CONSTRUCTOR}', но текущий URL: {driver.current_url}"

# Переход в конструктор по клику на логотип Stellar Burgers
def test_logo_transition_to_constructor(driver, wait):

    driver.get(BASE_URL)

    logo = wait.until(EC.element_to_be_clickable(LoginPageLocators.LOGO_LINK))
    logo.click()

    wait.until(EC.url_contains(BASE_URL + PATH_CONSTRUCTOR))

    wait.until(EC.visibility_of_element_located(LoginPageLocators.MAIN_LOGIN_BUTTON)) 
    assert BASE_URL + PATH_CONSTRUCTOR in driver.current_url, f"Ошибка: ожидался URL '{BASE_URL + PATH_CONSTRUCTOR}', но текущий URL: {driver.current_url}"


# Тест выхода из аккаунта
def test_logout_from_profile(driver, wait):
    # Авторизация прямо в тесте
    driver.get(BASE_URL)
    login_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.MAIN_LOGIN_BUTTON))
    login_btn.click()

    email_input = wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT))
    password_input = wait.until(EC.visibility_of_element_located(LoginPageLocators.PASSWORD_INPUT))

    email_input.send_keys(LOGIN_EMAIL)
    password_input.send_keys(LOGIN_PASSWORD)

    submit_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.LOGIN_FORM_SUBMIT_BUTTON))
    submit_btn.click()

    wait.until(EC.visibility_of_element_located(LoginPageLocators.PLACE_ORDER_BUTTON))

    # Теперь выполняем тест выхода из профиля
    driver.get(BASE_URL + PATH_PROFILE)

    logout_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.LOGOUT_BUTTON))
    logout_btn.click()

    wait.until(EC.url_contains(BASE_URL + PATH_LOGIN))
    wait.until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_FORM_SUBMIT_BUTTON))

    assert BASE_URL + PATH_LOGIN in driver.current_url, f"Ошибка: ожидался URL '{BASE_URL + PATH_LOGIN}', но текущий URL: {driver.current_url}" 
 
