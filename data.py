from faker import Faker

faker = Faker()

# генератор рандомных данных
def generate_random_credentials():
    full_name = faker.name()
    email = faker.email()
    password = faker.password(length = 6)
    return full_name, email, password


