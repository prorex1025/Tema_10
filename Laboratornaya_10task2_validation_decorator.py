"""
Лабораторная работа 10 - Задание 3
Обработка исключений для защиты функции от некорректных данных
"""

def safe_data_processor(data):
    """
    Безопасно обрабатывает данные пользователя
    с полной обработкой исключений

    Args:
        data: данные для обработки

    Returns:
        dict: результат обработки или информация об ошибке
    """
    result = {
        "success": False,
        "data": None,
        "error": None,
        "message": ""
    }

    try:
        print(f"🔧 Начало обработки данных: {data}")

        # Проверяем тип данных
        if not isinstance(data, int):
            raise TypeError(f"Ожидался int, получен {type(data).__name__}")

        # Проверяем диапазон
        if data < 0:
            raise ValueError("Данные не могут быть отрицательными")

        if data > 1000:
            raise ValueError("Данные слишком большие")

        # Имитируем полезную работу
        processed_data = {
            "original": data,
            "squared": data ** 2,
            "is_even": data % 2 == 0,
            "category": "small" if data < 100 else "large"
        }

        result["success"] = True
        result["data"] = processed_data
        result["message"] = "Данные успешно обработаны"

        print(f"✅ Обработка завершена успешно")

    except TypeError as e:
        result["error"] = "TypeError"
        result["message"] = f"Ошибка типа данных: {e}"
        print(f"❌ Ошибка типа: {e}")

    except ValueError as e:
        result["error"] = "ValueError"
        result["message"] = f"Ошибка значения: {e}"
        print(f"❌ Ошибка значения: {e}")

    except Exception as e:
        result["error"] = type(e).__name__
        result["message"] = f"Неожиданная ошибка: {e}"
        print(f"❌ Неожиданная ошибка: {e}")

    finally:
        # Этот блок выполняется ВСЕГДА
        print("🏁 Завершение обработки данных")
        print("-" * 40)

    return result

def demonstrate_exception_handling():
    """Демонстрация обработки исключений"""
    print("=== ДЕМОНСТРАЦИЯ ОБРАБОТКИ ИСКЛЮЧЕНИЙ ===\n")

    test_cases = [
        42,           # Корректные данные
        "hello",      # Неправильный тип
        -5,           # Отрицательное число
        1500,         # Слишком большое число
        3.14,         # Дробное число (не int)
        [1, 2, 3],    # Список
        None,         # None
        100,          # Граничное значение
    ]

    for test_data in test_cases:
        print(f"Обрабатываем: {test_data} ({type(test_data).__name__})")
        result = safe_data_processor(test_data)

        print(f"Результат: {result['message']}")
        if result['success']:
            print(f"Данные: {result['data']}")

        print()

def advanced_exception_demo():
    """Демонстрация продвинутой обработки исключений"""
    print("\n=== ПРОДВИНУТАЯ ОБРАБОТКА ИСКЛЮЧЕНИЙ ===\n")

    def complex_operation(x, y):
        """Сложная операция с множественными проверками"""
        try:
           