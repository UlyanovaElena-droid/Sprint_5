from faker import Faker

faker = Faker()

# генератор рандомных данных
def generate_random_credentials():
    full_name = faker.name()
    email = faker.email()
    password = faker.password(length = 6)
    return full_name, email, password

# фиксированные данные для проверок
def get_fixed_credentials():
    return "Elena_Ulyanova_59_555@ya.ru", "123654"