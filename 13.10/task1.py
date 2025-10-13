'''
Последовательно записан натуральный ряд чисел. Какая цифра стоит в N позиции?
Пример:
1234567891011 и N = 10 ответ - 0 (при нумерации с нуля)
'''


natural_number_series = ''

for i in range(1, 99999):
    natural_number_series += str(i)

# print(len(natural_number_series))
N = int(input('Введите число N: '))
print(natural_number_series[N])