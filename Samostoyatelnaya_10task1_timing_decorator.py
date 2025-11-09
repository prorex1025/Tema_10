"""
Самостоятельная работа 10 - Задание 2
Обработка исключений при работе с файлами
"""

class EmptyFileError(Exception):
    """Пользовательское исключение для пустых файлов"""
    pass

def read_file_safely(filename):
    """
    Безопасно читает файл с обработкой исключений

    Args:
        filename (str): имя файла для чтения

    Raises:
        EmptyFileError: если файл пустой
        FileNotFoundError: если файл не существует
        PermissionError: если нет прав доступа к файлу
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read().strip()  # Читаем и убираем пробелы

            if not content:  # Если файл пустой после удаления пробелов
                raise EmptyFileError("файл пустой")

            print(f"📖 Содержимое файла '{filename}':")
            print(content)

    except FileNotFoundError:
        print(f"❌ Ошибка: файл '{filename}' не найден")
    except PermissionError:
        print(f"❌ Ошибка: нет доступа к файлу '{filename}'")
    except EmptyFileError as e:
        print(f"❌ Ошибка: {e}")
    except UnicodeDecodeError:
        print(f"❌ Ошибка: невозможно прочитать файл '{filename}' (проблемы с кодировкой)")
    except Exception as e:
        print(f"❌ Неизвестная ошибка: {e}")

def create_test_files():
    """Создает тестовые файлы для демонстрации"""
    # Создаем пустой файл
    with open('empty_file.txt', 'w', encoding='utf-8') as f:
        pass  # Создаем полностью пустой файл

    # Создаем файл с содержимым
    with open('content_file.txt', 'w', encoding='utf-8') as f:
        f.write("Привет! Это тестовый файл.\n")
        f.write("Он содержит некоторую информацию.\n")
        f.write("Этот файл не пустой!")

if __name__ == '__main__':
    print("=== ОБРАБОТКА ИСКЛЮЧЕНИЙ ПРИ РАБОТЕ С ФАЙЛАМИ ===")

    # Создаем тестовые файлы
    create_test_files()
    print("✅ Созданы тестовые файлы")

    # Тестируем разные сценарии
    test_files = [
        'content_file.txt',  # Файл с содержимым
        'empty_file.txt',    # Пустой файл
        'nonexistent_file.txt',  # Несуществующий файл
    ]

    for filename in test_files:
        print(f"\n--- Попытка чтения '{filename}' ---")
        read_file_safely(filename)

    # Дополнительная демонстрация
    print(f"\n--- Дополнительные тесты ---")
    read_file_safely('/root/protected_file.txt')  # Файл без доступа (на Linux)