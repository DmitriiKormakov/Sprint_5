import random
import string
from data import UserData


def generate_email():
    
    random_digits = random.randint(100, 999)
    return f'dmitry_kormakov_31_{random_digits}@yandex.ru'


def generate_password():
    """
    Генерация случайного пароля длиной 8-12 символов
    Состоит из букв и цифр
    """
    length = random.randint(8, 12)
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))


def generate_name():
    """
    Генерация имени
    """
    return UserData.NAME