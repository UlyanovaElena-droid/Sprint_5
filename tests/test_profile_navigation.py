from selenium.webdriver.support import expected_conditions as EC
from locators import LoginPageLocators


# Переход в личный кабинет по клику на кнопку «Личный кабинет»
def test_profile_link_transition(driver, wait):

    driver.get("https://stellarburgers.education-services.ru/")

    profile_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.PROFILE_LINK))
    profile_btn.click()

    wait.until(EC.url_contains("/login")) 

# Переход из личного кабинета в конструктор по клику на «Конструктор»
def test_transition_from_profile_to_constructor(driver, wait):

    driver.get("https://stellarburgers.education-services.ru/login")

    constructor_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.CONSTRUCTOR_LINK))
    constructor_btn.click()

    wait.until(EC.url_contains("/")) 

    wait.until(EC.visibility_of_element_located(LoginPageLocators.MAIN_LOGIN_BUTTON)) 

# Переход в конструктор по клику на логотип Stellar Burgers
def test_logo_transition_to_constructor(driver, wait):

    driver.get("https://stellarburgers.education-services.ru/")

    logo = wait.until(EC.element_to_be_clickable(LoginPageLocators.LOGO_LINK))
    logo.click()

    wait.until(EC.url_contains("/"))

    wait.until(EC.visibility_of_element_located(LoginPageLocators.MAIN_LOGIN_BUTTON)) 

# Тест выхода из аккаунта
def test_logout_from_profile(authorized_driver, wait):

    authorized_driver.get("https://stellarburgers.education-services.ru/account/profile")

    logout_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.LOGOUT_BUTTON))
    logout_btn.click()
    
    wait.until(EC.url_contains("/login"))

    wait.until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_FORM_SUBMIT_BUTTON))
