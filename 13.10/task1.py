'''
Последовательно записан натуральный ряд чисел. Какая цифра стоит в N позиции?
Пример:
1234567891011 и N = 10 ответ - 0 (при нумерации с нуля)
'''


def find_num(n: int = 10):
    digits = 1
    while n >= 9 * (10 ** (digits - 1)) * digits:
        n -= 9 * (10 ** (digits - 1)) * digits
        digits += 1
    
    # Номер числа среди digits-значных
    number = 10 ** (digits - 1) + n // digits
    digit_index_in_number = n % digits

    return str(number)[digit_index_in_number]



if __name__ == '__main__':
    try:
        N = int(input('Введите число N: '))
    except:
        print('Я ж попросил число!')
    else:
        print(find_num(N))