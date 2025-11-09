"""
Самостоятельная работа 10 - Задание 5
Создание пользовательского исключения
"""

class NegativeBalanceError(Exception):
    """
    Пользовательское исключение для отрицательного баланса

    Attributes:
        balance (float): текущий баланс
        message (str): сообщение об ошибке
    """

    def __init__(self, balance, message="Баланс не может быть отрицательным"):
        self.balance = balance
        self.message = f"{message}. Текущий баланс: {balance}"
        super().__init__(self.message)

class InsufficientFundsError(Exception):
    """
    Пользовательское исключение для недостаточных средств

    Attributes:
        current_balance (float): текущий баланс
        requested_amount (float): запрашиваемая сумма
        message (str): сообщение об ошибке
    """

    def __init__(self, current_balance, requested_amount):
        self.current_balance = current_balance
        self.requested_amount = requested_amount
        self.message = (f"Недостаточно средств! "
                       f"Баланс: {current_balance}, "
                       f"Запрошено: {requested_amount}, "
                       f"Не хватает: {requested_amount - current_balance}")
        super().__init__(self.message)

class BankAccount:
    """
    Класс банковского счета с обработкой пользовательских исключений
    """

    def __init__(self, account_holder, initial_balance=0):
        """
        Инициализация банковского счета

        Args:
            account_holder (str): владелец счета
            initial_balance (float): начальный баланс

        Raises:
            NegativeBalanceError: если начальный баланс отрицательный
        """
        if initial_balance < 0:
            raise NegativeBalanceError(initial_balance)

        self.account_holder = account_holder
        self._balance = initial_balance
        print(f"✅ Счет создан для {account_holder}. Баланс: {initial_balance}")

    def deposit(self, amount):
        """
        Пополнение счета

        Args:
            amount (float): сумма для пополнения

        Raises:
            ValueError: если сумма отрицательная
        """
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть положительной")

        self._balance += amount
        print(f"💵 Пополнение: +{amount}. Новый баланс: {self._balance}")

    def withdraw(self, amount):
        """
        Снятие средств со счета

        Args:
            amount (float): сумма для снятия

        Raises:
            ValueError: если сумма отрицательная
            InsufficientFundsError: если недостаточно средств
        """
        if amount <= 0:
            raise ValueError("Сумма снятия должна быть положительной")

        if amount > self._balance:
            raise InsufficientFundsError(self._balance, amount)

        self._balance -= amount
        print(f"💸 Снятие: -{amount}. Новый баланс: {self._balance}")
        return amount

    def get_balance(self):
        """Возвращает текущий баланс"""
        return self._balance

    def transfer(self, amount, target_account):
        """
        Перевод средств на другой счет

        Args:
            amount (float): сумма перевода
            target_account (BankAccount): целевой счет

        Raises:
            InsufficientFundsError: если недостаточно средств
        """
        print(f"\n🔄 Перевод {amount} от {self.account_holder} к {target_account.account_holder}")

        try:
            withdrawn = self.withdraw(amount)
            target_account.deposit(withdrawn)
            print(f"✅ Перевод успешно завершен!")

        except InsufficientFundsError as e:
            print(f"❌ Ошибка перевода: {e}")
            raise

def demonstrate_custom_exceptions():
    """Демонстрация пользовательских исключений"""
    print("=== ДЕМОНСТРАЦИЯ ПОЛЬЗОВАТЕЛЬСКИХ ИСКЛЮЧЕНИЙ ===\n")

    # Тест 1: Создание счета с отрицательным балансом
    print("1. ПОПЫТКА СОЗДАНИЯ СЧЕТА С ОТРИЦАТЕЛЬНЫМ БАЛАНСОМ:")
    try:
        bad_account = BankAccount("Неудачник", -100)
    except NegativeBalanceError as e:
        print(f"❌ Поймано исключение: {e}")

    # Тест 2: Нормальная работа счета
    print("\n2. СОЗДАНИЕ И РАБОТА С НОРМАЛЬНЫМ СЧЕТОМ:")
    try:
        account1 = BankAccount("Иван", 1000)
        account1.deposit(500)
        account1.withdraw(200)

        # Попытка снять слишком много
        print("\n3. ПОПЫТКА СНЯТИЯ СЛИШКОМ БОЛЬШОЙ СУММЫ:")
        account1.withdraw(2000)

    except InsufficientFundsError as e:
        print(f"❌ Поймано исключение: {e}")
    except Exception as e:
        print(f"❌ Неожиданная ошибка: {e}")

    # Тест 3: Перевод между счетами
    print("\n4. ПЕРЕВОДЫ МЕЖДУ СЧЕТАМИ:")
    try:
        account2 = BankAccount("Мария", 500)
        account3 = BankAccount("Петр", 300)

        # Успешный перевод
        account2.transfer(200, account3)

        # Неуспешный перевод
        account3.transfer(400, account2)

    except (InsufficientFundsError, NegativeBalanceError) as e:
        print(f"❌ Поймано исключение: {e}")

    # Тест 4: Неправильное использование
    print("\n5. НЕПРАВИЛЬНОЕ ИСПОЛЬЗОВАНИЕ:")
    try:
        account1.deposit(-50)  # Отрицательное пополнение
    except ValueError as e:
        print(f"❌ Поймано исключение: {e}")

if __name__ == '__main__':
    demonstrate_custom_exceptions()

    print("\n" + "="*50)
    print("ОБЪЯСНЕНИЕ ПОЛЬЗОВАТЕЛЬСКИХ ИСКЛЮЧЕНИЙ:")
    print("="*50)
    print("""
Созданные пользовательские исключения:

1. NegativeBalanceError:
   - Наследуется от Exception
   - Используется при попытке создать счет с отрицательным балансом
   - Содержит информацию о текущем балансе

2. InsufficientFundsError:
   - Наследуется от Exception  
   - Используется при недостатке средств для операции
   - Содержит информацию о текущем балансе и запрошенной сумме

Преимущества пользовательских исключений:
- Более точная семантика ошибок
- Возможность передавать дополнительную информацию
- Улучшенная читаемость кода
- Лучшая обработка специфичных сценариев
    """)