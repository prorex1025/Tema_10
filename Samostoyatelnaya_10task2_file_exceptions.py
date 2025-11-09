"""
Самостоятельная работа 10 - Задание 3
Проверка типов данных с обработкой исключений
"""

def add_two_to_number():
    """
    Функция складывает 2 с введенным пользователем числом
    Обрабатывает неподходящие типы данных
    """
    print("=== СЛОЖЕНИЕ ЧИСЛА С 2 ===")

    while True:
        user_input = input("\nВведите число (или 'quit' для выхода): ")

        if user_input.lower() == 'quit':
            print("👋 Выход из программы...")
            break

        try:
            # Пытаемся преобразовать ввод в число
            number = float(user_input)  # Используем float для поддержки дробных чисел
            result = 2 + number
            print(f"✅ Результат: 2 + {number} = {result}")

        except ValueError:
            print("❌ Неподходящий тип данных. Ожидалось число.")
            print(f"   Вы ввели: '{user_input}' (тип: {type(user_input).__name__})")

        except Exception as e:
            print(f"❌ Неожиданная ошибка: {e}")

def test_scenarios():
    """
    Функция для тестирования различных сценариев ввода
    """
    print("\n=== ТЕСТОВЫЕ СЦЕНАРИИ ===")

    test_inputs = [
        "5",           # Корректное целое число
        "3.14",        # Корректное дробное число
        "hello",       # Строка (вызовет исключение)
        "123abc",      # Смешанный ввод (вызовет исключение)
        "-10",         # Отрицательное число
        "0",           # Ноль
        "1e10",        # Научная нотация
        "",            # Пустая строка (вызовет исключение)
    ]

    for test_input in test_inputs:
        print(f"\nТест ввода: '{test_input}'")
        try:
            number = float(test_input)
            result = 2 + number
            print(f"✅ Успех: 2 + {number} = {result}")
        except ValueError:
            print("❌ Неподходящий тип данных. Ожидалось число.")
        except Exception as e:
            print(f"❌ Другая ошибка: {e}")

if __name__ == '__main__':
    # Запускаем интерактивный режим
    add_two_to_number()

    # Демонстрируем тестовые сценарии
    test_scenarios()