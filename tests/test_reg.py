from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators import RegistrationPageLocators
from data import generate_random_credentials

# Успешная регистрация
def test_successful_registration(driver, wait):
    full_name, email, password = generate_random_credentials()

    driver.get("https://stellarburgers.education-services.ru/register")
    
    
    name_input = wait.until(EC.visibility_of_element_located(RegistrationPageLocators.FULL_NAME_FIELD))
    name_input.send_keys(full_name)

    email_input = wait.until(EC.visibility_of_element_located(RegistrationPageLocators.EMAIL_FIELD))
    email_input.send_keys(email)

    password_input = wait.until(EC.visibility_of_element_located(RegistrationPageLocators.PASSWORD_FIELD))
    password_input.send_keys(password)

    register_button = wait.until(EC.element_to_be_clickable(RegistrationPageLocators.REGISTER_BUTTON))
    register_button.click()

    # wait.until(EC.url_contains("/login"))
    wait.until(EC.invisibility_of_element_located(RegistrationPageLocators.FULL_NAME_FIELD))

# ошибка некорректного пароля
def test_registration_with_invalid_password(driver, wait):
    full_name, email, _ = generate_random_credentials()

    driver.get("https://stellarburgers.education-services.ru/register")

    name_input = wait.until(EC.visibility_of_element_located(RegistrationPageLocators.FULL_NAME_FIELD))
    name_input.send_keys(full_name)

    email_input = wait.until(EC.visibility_of_element_located(RegistrationPageLocators.EMAIL_FIELD))
    email_input.send_keys(email)

    password_input = wait.until(EC.visibility_of_element_located(RegistrationPageLocators.PASSWORD_FIELD))
    password_input.send_keys("123")

    register_button = wait.until(EC.element_to_be_clickable(RegistrationPageLocators.REGISTER_BUTTON))
    register_button.click()

    error_message = wait.until(EC.visibility_of_element_located(RegistrationPageLocators.PASSWORD_ERROR_MESSAGE))

    expected_error = "Некорректный пароль"
    assert expected_error in error_message.text, f"Ожидалась ошибка: '{expected_error}', но получена: '{error_message.text}'" 

