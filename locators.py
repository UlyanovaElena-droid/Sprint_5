from selenium.webdriver.common.by import By

# Поля регистрации 
class RegistrationPageLocators:
    FULL_NAME_FIELD = (By.XPATH, "//label[text()='Имя']/following-sibling::input") # Поле регистрации Имя
    EMAIL_FIELD = (By.XPATH, "//label[text()='Email']/following-sibling::input") # Поле регистрации Email
    PASSWORD_FIELD = (By.NAME, "Пароль") # Поле регистрации Пароль
    REGISTER_BUTTON = (By.XPATH, "//button[contains(text(), 'Зарегистрироваться')]") # Кнопка регистрации
    PASSWORD_ERROR_MESSAGE = (By.XPATH, "//p[contains(text(), 'Некорректный пароль')]") # Сообщение об ошибке некорректного пароля

# Кнопки входа с разных страниц
class LoginPageLocators:
    MAIN_LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]") # Кнопка Войти в аккаунт на главной странице
    PROFILE_LINK = (By.XPATH, "//*[contains(text(), 'Личный Кабинет')]") # Переход в личный кабинет
    LOGIN_FORM_SUBMIT_BUTTON = (By.XPATH, "//button[contains(@class, 'button_button') and contains(text(), 'Войти')]") # Кнопка Войти в личном кабинете
    REGISTER_BUTTON = (By.XPATH, "//a[contains(text(), 'Зарегистрироваться')]") 
    LOGIN_FROM_REG_LINK = (By.XPATH, "//a[contains(@class, 'Auth_link') and contains(text(), 'Войти')]")  # Кнопка Войти в форме регистрации
    LOGIN_FROM_FORGOT_LINK = (By.XPATH, "//a[contains(@class, 'Auth_link') and contains(text(), 'Войти')]") # Кнопка Войти в форме восстановления
    RESET_PASSWORD_BUTTON = (By.XPATH, "//*[contains(text(), 'Восстановить пароль')]")

# Локаторы для полей формы
    EMAIL_INPUT = (By.XPATH, "//label[contains(text(), 'Email')]/following-sibling::input[1]")
    PASSWORD_INPUT = (By.XPATH, "//label[contains(text(), 'Пароль')]/following-sibling::input[1]")

# Локаторы навигации
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[contains(text(), 'Оформить заказ')]") # Кнопка Оформить заказ для проверки успеха входа
    CONSTRUCTOR_LINK = (By.XPATH, "//p[contains(@class, 'AppHeader_header__linkText') and contains(text(), 'Конструктор')]") # Кнопка Конструктор из Личного кабинета
    LOGO_LINK = (By.CSS_SELECTOR, "div[class^='AppHeader_header__logo'] a[href='/']") # Локатор перехода по логотипу
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выход')]") # Кнопка выхода из аккаунта в Личном кабинете


class ConstructorTabLocators:
    BUNS_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab') and .//span[text()='Булки']]") # Конструктор Булки
    SAUCES_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab')][.//span[text()='Соусы']]") # Конструктор Соусы
    INGREDIENTS_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab')][.//span[text()='Начинки']]") # Конструктор Начинки 

    # Локаторы ЗАГОЛОВКОВ (для проверки перехода)
    BUNS_HEADER = (By.XPATH, "//h2[contains(text(), 'Булки')]")
    SAUCES_HEADER = (By.XPATH, "//h2[contains(text(), 'Соусы')]")
    INGREDIENTS_HEADER = (By.XPATH, "//h2[contains(text(), 'Начинки')]") 
