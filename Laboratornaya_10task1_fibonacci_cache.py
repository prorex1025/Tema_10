"""
Лабораторная работа 10 - Задание 2
Декоратор для валидации данных пользователя
"""

from functools import wraps

def validate_user_data(func):
    """
    Декоратор для проверки корректности данных пользователя
    Проверяет, что возраст между 0 и 130 лет
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        # Берем первые два аргумента (имя и возраст)
        if len(args) >= 2:
            name = args[0]
            age = args[1]
        else:
            # Если аргументы переданы как ключевые
            name = kwargs.get('name', 'Неизвестно')
            age = kwargs.get('age', 0)

        # Валидация возраста
        if not isinstance(age, (int, float)) or age <= 0 or age >= 130:
            print(f"❌ Ошибка валидации: некорректный возраст '{age}'")
            print("   Возраст должен быть числом между 0 и 130")
            return None

        print(f"✅ Данные прошли валидацию: {name}, {age} лет")
        return func(*args, **kwargs)

    return wrapper

@validate_user_data
def register_user(name, age):
    """
    Функция регистрации пользователя

    Args:
        name (str): имя пользователя
        age (int): возраст пользователя
    """
    print(f"👤 Пользователь {name} ({age} лет) успешно зарегистрирован!")
    return {"name": name, "age": age}

@validate_user_data
def create_user_profile(name, age, email=None, city=None):
    """
    Создание профиля пользователя с дополнительными данными

    Args:
        name (str): имя пользователя
        age (int): возраст пользователя
        email (str): email (опционально)
        city (str): город (опционально)
    """
    profile = {
        "name": name,
        "age": age,
        "email": email,
        "city": city
    }
    print(f"📝 Создан профиль: {profile}")
    return profile

def test_validation():
    """Тестирование декоратора валидации"""
    print("=== ТЕСТИРОВАНИЕ ДЕКОРАТОРА ВАЛИДАЦИИ ===\n")

    test_cases = [
        # (name, age, description)
        ("Анна", 25, "Корректные данные"),
        ("Петр", -5, "Отрицательный возраст"),
        ("Мария", 150, "Слишком большой возраст"),
        ("Иван", "25", "Возраст как строка"),
        ("Ольга", 0, "Нулевой возраст"),
        ("Сергей", 45.5, "Дробный возраст"),
    ]

    for name, age, description in test_cases:
        print(f"\n--- Тест: {description} ---")
        print(f"Ввод: имя='{name}', возраст={age} ({type(age).__name__})")

        try:
            result = register_user(name, age)
            if result:
                print("✅ Регистрация успешна")
            else:
                print("❌ Регистрация не удалась")
        except Exception as e:
            print(f"❌ Ошибка: {e}")

    # Тест с дополнительными параметрами
    print(f"\n--- Тест с дополнительными параметрами ---")
    create_user_profile("Алексей", 30, email="alex@example.com", city="Москва")

    # Тест с ключевыми аргументами
    print(f"\n--- Тест с ключевыми аргументами ---")
    create_user_profile(name="Дарья", age=28)

if __name__ == '__main__':
    test_validation()

    print("\n" + "="*50)
    print("ОБЪЯСНЕНИЕ ДЕКОРАТОРА:")
    print("="*50)
    print("""
Декоратор validate_user_data:

1. Перехватывает аргументы функции
2. Проверяет первые два аргумента (имя и возраст)
3. Валидирует возраст:
   - Должен быть числом (int или float)
   - Должен быть между 0 и 130
4. Если валидация успешна - выполняет оригинальную функцию
5. Если валидация не пройдена - возвращает None

Особенности:
- Работает с позиционными и ключевыми аргументами
- Использует @wraps для сохранения метаданных функции
- Не зависит от количества дополнительных параметров
    """)