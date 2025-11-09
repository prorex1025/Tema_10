"""
Лабораторная работа 10 - Задание 1
Сравнение производительности Фибоначчи с декоратором @lru_cache и без
"""

import time
from functools import lru_cache

def fibonacci_recursive(n):
    """
    Рекурсивное вычисление Фибоначчи (медленная версия)

    Args:
        n (int): номер числа Фибоначчи

    Returns:
        int: n-ное число Фибоначчи
    """
    if n <= 1:
        return n
    return fibonacci_recursive(n-1) + fibonacci_recursive(n-2)

@lru_cache(maxsize=None)
def fibonacci_cached(n):
    """
    Рекурсивное вычисление Фибоначчи с кэшированием

    Args:
        n (int): номер числа Фибоначчи

    Returns:
        int: n-ное число Фибоначчи
    """
    if n <= 1:
        return n
    return fibonacci_cached(n-1) + fibonacci_cached(n-2)

def measure_performance():
    """Измерение производительности разных реализаций"""
    n = 35  # Достаточно большое число для демонстрации

    print("=== СРАВНЕНИЕ ПРОИЗВОДИТЕЛЬНОСТИ ФИБОНАЧЧИ ===\n")

    # Тест без кэширования
    print("1. РЕКУРСИЯ БЕЗ КЭШИРОВАНИЯ:")
    start_time = time.time()
    try:
        result_slow = fibonacci_recursive(n)
        end_time = time.time()
        print(f"   Результат: {result_slow}")
        print(f"   Время выполнения: {end_time - start_time:.2f} секунд")
    except KeyboardInterrupt:
        print("   ⏰ Прервано: выполнение заняло слишком много времени!")

    # Тест с кэшированием
    print("\n2. РЕКУРСИЯ С @lru_cache:")
    start_time = time.time()
    result_fast = fibonacci_cached(n)
    end_time = time.time()
    print(f"   Результат: {result_fast}")
    print(f"   Время выполнения: {end_time - start_time:.6f} секунд")

    # Демонстрация эффективности для меньших чисел
    print("\n3. СРАВНЕНИЕ ДЛЯ РАЗНЫХ N:")
    test_values = [10, 20, 30, 35]

    for test_n in test_values:
        print(f"\n   n = {test_n}:")

        # С кэшем (предварительно очищаем кэш)
        fibonacci_cached.cache_clear()
        start_time = time.time()
        fib_cached = fibonacci_cached(test_n)
        cached_time = time.time() - start_time

        # Без кэша (только для маленьких n)
        if test_n <= 30:
            start_time = time.time()
            fib_plain = fibonacci_recursive(test_n)
            plain_time = time.time() - start_time
            print(f"      Без кэша: {plain_time:.6f} сек")
        else:
            plain_time = ">10 сек"
            print(f"      Без кэша: {plain_time}")

        print(f"      С кэшем:  {cached_time:.6f} сек")

def explain_lru_cache():
    """Объяснение работы @lru_cache"""
    print("\n" + "="*50)
    print("ОБЪЯСНЕНИЕ @lru_cache:")
    print("="*50)
    print("""
@lru_cache(maxsize=None) - декоратор для мемоизации (кэширования):

Как работает:
1. При первом вызове функции с аргументами результат вычисляется
2. Результат сохраняется в кэше вместе с аргументами
3. При повторном вызове с теми же аргументами результат берется из кэша

Преимущества для Фибоначчи:
- Избегаем повторных вычислений для одинаковых n
- Сложность уменьшается с O(2^n) до O(n)
- Значительно ускоряет рекурсивные вычисления

Параметр maxsize:
- None: неограниченный размер кэша
- Число: максимальное количество записей в кэше
    """)

if __name__ == '__main__':
    measure_performance()
    explain_lru_cache()