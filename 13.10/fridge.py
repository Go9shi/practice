from decimal import Decimal
from datetime import datetime, date

DATE_FORMAT = '%Y-%m-%d'
goods = {
    'Пельмени Универсальные': [
        # Первая партия продукта 'Пельмени Универсальные':
        {'amount': Decimal('0.5'), 'expiration_date': date(2023, 7, 15)},
        # Вторая партия продукта 'Пельмени Универсальные':
        {'amount': Decimal('2'), 'expiration_date': date(2023, 8, 1)},
    ],
    'Вода': [
        {'amount': Decimal('1.5'), 'expiration_date': None}
    ],
}

def parse_date(date_str: str):
    try:
        return datetime.strptime(date_str, DATE_FORMAT).date()
    except:
        return None


def add(title: str = 'Аджика', amount: Decimal = Decimal('1'), expiration_date = None):
    expiration_date = parse_date(expiration_date)

    if title in goods:
        goods[title] += [{'amount': amount, 'expiration_date': expiration_date}]
    else:
        goods[title] = [{'amount': amount, 'expiration_date': expiration_date}]


def add_by_note(s:str = 'Аджика 1 2025-10-13'):
    
    s = s.split(' ')
    expiration_date = parse_date(s[-1])

    if expiration_date:
        amount = s[-2]
        title = ' '.join(s[-3::-1])
    else:
        amount = s[-1]
        title = ' '.join(s[-2::-1])

    
    amount = Decimal(amount)
    add(title=title, amount=amount, expiration_date=expiration_date)



if __name__ == '__main__':
    add_by_note(input())