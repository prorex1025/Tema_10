"""
Самостоятельная работа 10 - Задание 4
Создание пользовательского декоратора
"""

import functools

def format_output(style="basic"):
    """
    Декоратор для форматирования вывода функций

    Args:
        style (str): стиль форматирования ('basic', 'fancy', 'minimal')

    Returns:
        decorator: декоратор с выбранным стилем
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Предварительное форматирование
            if style == "fancy":
                print("✨" * 20)
                print(f"🚀 Запуск функции: {func.__name__}")
                print("✨" * 20)
            elif style == "minimal":
                print(f"> {func.__name__}...")

            # Выполнение оригинальной функции
            result = func(*args, **kwargs)

            # Пост-форматирование
            if style == "fancy":
                print("✅" * 20)
                print(f"🎉 Функция {func.__name__} завершена!")
                print(f"📊 Результат: {result}")
                print("✅" * 20)
            elif style == "minimal":
                print(f"< {func.__name__} = {result}")
            else:  # basic
                print(f"Функция '{func.__name__}' вернула: {result}")

            return result
        return wrapper
    return decorator

# Применяем декораторы с разными стилями
@format_output(style="fancy")
def calculate_statistics(numbers):
    """
    Вычисляет статистику для списка чисел

    Args:
        numbers (list): список чисел

    Returns:
        dict: словарь со статистикой
    """
    if not numbers:
        return {"error": "пустой список"}

    stats = {
        "сумма": sum(numbers),
        "среднее": sum(numbers) / len(numbers),
        "максимум": max(numbers),
        "минимум": min(numbers),
        "количество": len(numbers)
    }
    return stats

@format_output(style="minimal")
def greet_user(name, age):
    """
    Приветствует пользователя

    Args:
        name (str): имя пользователя
        age (int): возраст пользователя

    Returns:
        str: приветственное сообщение
    """
    return f"Привет, {name}! Тебе {age} лет."

@format_output(style="basic")
def fibonacci_sequence(n):
    """
    Генерирует последовательность Фибоначчи

    Args:
        n (int): количество чисел

    Returns:
        list: последовательность Фибоначчи
    """
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]

    sequence = [0, 1]
    for i in range(2, n):
        sequence.append(sequence[i-1] + sequence[i-2])

    return sequence

def demonstrate_decorators():
    """Демонстрация работы декораторов"""
    print("=== ДЕМОНСТРАЦИЯ ПОЛЬЗОВАТЕЛЬСКИХ ДЕКОРАТОРОВ ===\n")

    print("1. СТАТИСТИКА ЧИСЕЛ (fancy стиль):")
    numbers = [10, 20, 30, 40, 50]
    calculate_statistics(numbers)

    print("\n2. ПРИВЕТСТВИЕ (minimal стиль):")
    greet_user("Анна", 25)

    print("\n3. ПОСЛЕДОВАТЕЛЬНОСТЬ ФИБОНАЧЧИ (basic стиль):")
    fibonacci_sequence(8)

    print("\n4. ПРОВЕРКА НА ПУСТОМ СПИСКЕ:")
    calculate_statistics([])

if __name__ == '__main__':
    demonstrate_decorators()

    print("\n" + "="*50)
    print("ОБЪЯСНЕНИЕ РАБОТЫ ДЕКОРАТОРА:")
    print("="*50)
    print("""
Декоратор format_output работает следующим образом:

1. Принимает параметр style для выбора стиля форматирования
2. Возвращает функцию-декоратор, которая:
   - Добавляет оформление перед выполнением функции
   - Выполняет оригинальную функцию
   - Добавляет оформление после выполнения
   - Возвращает результат оригинальной функции

Преимущества:
- Универсальность: работает с любыми функциями
- Гибкость: разные стили через параметры
- Сохранение метаданных: использует @functools.wraps
    """)