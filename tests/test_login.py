from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By 
from locators import LoginPageLocators
from data import get_fixed_credentials


# Вход по кнопке «Войти в аккаунт» на главной.
def test_login_from_main_page(driver, wait):
    driver.get("https://stellarburgers.education-services.ru/")
    
    btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.MAIN_LOGIN_BUTTON))
    btn.click()

    email_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), 'Email')]/following-sibling::input[1]")))
    password_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), 'Пароль')]/following-sibling::input[1]")))

    
    email, password = get_fixed_credentials()
    email_input.send_keys(email)
    password_input.send_keys(password)

    submit_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.LOGIN_FORM_SUBMIT_BUTTON))
    submit_btn.click()

    wait.until(EC.visibility_of_element_located(LoginPageLocators.PLACE_ORDER_BUTTON))

# Вход через кнопку «Личный кабинет»
def test_login_from_profile_link(driver, wait):
    driver.get("https://stellarburgers.education-services.ru/")

    profile_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.PROFILE_LINK))
    profile_btn.click()

    email_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), 'Email')]/following-sibling::input[1]")))
    password_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), 'Пароль')]/following-sibling::input[1]")))

    
    email, password = get_fixed_credentials()
    email_input.send_keys(email)
    password_input.send_keys(password)

    submit_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.LOGIN_FORM_SUBMIT_BUTTON))
    submit_btn.click()

    wait.until(EC.visibility_of_element_located(LoginPageLocators.PLACE_ORDER_BUTTON))


# Вход через кнопку в форме регистрации
def test_login_from_register_form(driver, wait):
    driver.get("https://stellarburgers.education-services.ru/register")

    login_link = wait.until(EC.element_to_be_clickable(LoginPageLocators.LOGIN_FROM_REG_LINK))
    login_link.click()

    email_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), 'Email')]/following-sibling::input[1]")))
    password_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), 'Пароль')]/following-sibling::input[1]")))

    
    email, password = get_fixed_credentials()
    email_input.send_keys(email)
    password_input.send_keys(password)

    submit_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.LOGIN_FORM_SUBMIT_BUTTON))
    submit_btn.click()

    wait.until(EC.visibility_of_element_located(LoginPageLocators.PLACE_ORDER_BUTTON))


# Вход через кнопку в форме восстановления пароля
def test_login_from_forgot_password_form(driver, wait):
    driver.get("https://stellarburgers.education-services.ru/forgot-password")

    login_link = wait.until(EC.element_to_be_clickable(LoginPageLocators.LOGIN_FROM_FORGOT_LINK))
    login_link.click()

    email_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), 'Email')]/following-sibling::input[1]")))
    password_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), 'Пароль')]/following-sibling::input[1]")))

    
    email, password = get_fixed_credentials()
    email_input.send_keys(email)
    password_input.send_keys(password)

    submit_btn = wait.until(EC.element_to_be_clickable(LoginPageLocators.LOGIN_FORM_SUBMIT_BUTTON))
    submit_btn.click()

    wait.until(EC.visibility_of_element_located(LoginPageLocators.PLACE_ORDER_BUTTON))