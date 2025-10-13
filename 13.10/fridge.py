from decimal import Decimal
from datetime import datetime, date
import os

clear = lambda: os.system('cls') # Стирает cmd
DATE_FORMAT = '%Y-%m-%d'
goods = {
    'Пельмени Универсальные': [
        # Первая партия продукта 'Пельмени Универсальные':
        {'amount': Decimal('0.5'), 'expiration_date': date(2023, 7, 15)},
        # Вторая партия продукта 'Пельмени Универсальные':
        {'amount': Decimal('2'), 'expiration_date': date(2023, 8, 1)},
    ],
    'Пельмени Ариант': [
        # Первая партия продукта 'Пельмени Универсальные':
        {'amount': Decimal('0.8'), 'expiration_date': date(2025, 10, 13)}
    ],
    'Вода': [
        {'amount': Decimal('1.5'), 'expiration_date': None}
    ],
}


def parse_date(date_str: str) -> date:
    '''
    Парсит дату
    Если строка - дата, то возвращаем дату
    Если нет - то ничего
    '''
    try:
        return datetime.strptime(date_str, DATE_FORMAT).date()
    except:
        return None


def add(title: str = 'Аджика', amount: Decimal = Decimal('1'), expiration_date = None):
    '''
    Добавляет новые продукты в холодильник
    '''

    if title in goods: # Если продукт уже в холодильникеЮ то кидаем к сородичам
        goods[title] += [{'amount': amount, 'expiration_date': expiration_date}]
    else: # Если продукт новенький
        goods[title] = [{'amount': amount, 'expiration_date': expiration_date}]


def add_by_note(s:str = 'Аджика 1 2025-10-13'):
    '''
    Добавляет новые продукты, беря данные из строки
    '''
    s = s.split(' ') # Разбиваем строку по пробелам
    expiration_date = parse_date(s[-1]) # Пытаемся распарсить дату

    if expiration_date: # Если есть дата
        amount = s[-2] # Кол-во это 2 элемент с конца
        title = ' '.join(s[-3::-1]) # Название это все начало
    else:
        amount = s[-1] # Кол-во это 1 элемент с конца
        title = ' '.join(s[-2::-1]) # Название это все начало

    
    amount = Decimal(amount) # Форматируем кол-во
    add(title=title, amount=amount, expiration_date=expiration_date)  # Добавляем в холодильник
    return title, amount, expiration_date


def find(s: str = 'Пельмени') -> dict:
    '''
    Ищет нужные продукты в холодильнике и возвращает их
    Может принимать примерное значение, например "пельмени" без указания фирмы
    '''
    s = s.lower()
    ans = {}
    for i in goods.keys():
        if i.lower().count(s):
            ans[i] = goods[i]
    return ans


def amount(s: str = 'Пельмени') -> Decimal:
    '''
    Считает сколько есть в холодилнике того или иного продукта
    Может принимать примерное значение, например "пельмени" без указания фирмы
    '''
    products = find(s) # Список с продуктами которые нам нужны и они есть в холодильнике
    count = 0 # Колво скоько есть продукта
    for product in products.keys():
        for i in products[product]:
            count += i['amount']
    
    return count


def put_food_in_refrigerator(error: bool = False): # error - передается true когда юзер вводит что-то не то
    """
    Функция, взаимодействующая с юзером
    Добавляет продукт, который попросит юзер
    """
    clear()
    if error:
        print('Произошла ошибка! Давай попробуем еще раз.')
    else:
        print('Прекрасно! Я вижу, ты купил новые продукты!')
    print('Что будем ложить? ')
    print('Напиши в формате: {НАЗВАНИЕ} {КОЛ_ВО} {ГОД-МЕСЯЦ-ДЕНЬ (опционально)}')
    s = input()

    try:
        title, amount, expiration_date = add_by_note(s) # Добавляем продукты в холодильник и запоминаем что мы добавили
    except:
        put_food_in_refrigerator(error=True)
    else:
        print(f'Отлично! Ты успешно добавил {title} в кол-ве {amount} кг')
        input('Нажмите enter, чтобы продолжить')
        menu()


def find_food_in_refrigerator():
    """
    Функция, взаимодействующая с юзером
    Ищет продукты, который попросит юзер
    """
    clear()
    print('Воу! Да ты проголодался!!!')
    print('Что хочешь найти? ')
    print('Напиши название продукта (можно приблизительно)')
    s = input('Ввод: ')
    response = find(s) # Получаем все подходящие продукты
    total = amount(s) # Вес всех подходящих продуктов

    if not response:
        print('К сожалению, я ничего не нашел(((')
        input('Нажмите enter, чтобы продолжить')
        menu()
    else:
        print('Нашел!')
        print("-" * 50)

        for product in response.keys(): # Перебираем каждый продукт
            print(f'📦 {product}:')
            count_of_part = 0  # Номер партии
            for part in response[product]: # Перебираем партии данного продукта
                count_of_part += 1
                if part['expiration_date']: # Если указана дата
                    print(f'• Партия {count_of_part}: {part['amount']} кг, срок годности: {part['expiration_date']}')
                else: # Если нет
                    print(f'• Партия {count_of_part}: {part['amount']} кг')
        
        
        print("-" * 50)
        print(f'Всего: {total} кг')
        input('Нажмите enter, чтобы продолжить')
        menu()


def menu(error: bool = False): # error - передается true когда юзер вводит что-то не то
    '''
    Основное меню программы
    '''
    while True:
        clear()
        if error: # Если юзер написал что-то непонятное 
            print('Не понял! Давайте еще раз.')
        else:
            print('Доброго времени суток! Вы находитесь в главном меню Холодильника.')
            print(f'На данный момент холодильник забит {amount('')} кг еды!')
        print('Возможные операции:')
        print('1. Положить продукты в холодильник')
        print('2. Найти продукты в холодильнике')
        choice = input('Какое действие Вы хотите сделать? Напишите ТОЛЬКО цифру: ')

        if choice=='1':
            put_food_in_refrigerator()
        elif choice=='2':
            find_food_in_refrigerator()
        else:
            menu(error=True)



if __name__ == '__main__':
    menu()