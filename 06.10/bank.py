import random
import time
import os

clear = lambda: os.system('cls') # Стирает cmd

bank_accounts = {1234: 100}

def menu():
    while True:
        clear()
        print('Доброго времени суток! Вы находитесь в главном меню банка ТруБанк.')
        print(f'На данный момент в банке зарегистрированно {len(bank_accounts)} счета/ов')
        print('Возможные операции:')
        print('1. Перевод')
        print('2. Пополнение счета')
        print('3. Списание со счета')
        print('4. Проверка баланса счета')
        print('5. Создание счета')
        input('Какое действие Вы хотите сделать? Напишите ТОЛЬКО цифру: ')










menu()