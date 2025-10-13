'''

Дано математическое выражение. Определить, корректно ли расставлены скобки.
Минимум - что их количество и положение корректно.
Максимума нет. Если смогут дать нормальный алгоритм, проверяющий корректность всего выражения - отлично. Пример для максимума: “(2+2)2”.


Можно проверить этим: (((((2)))((1((23))))(4333)))
Эта строка верна
'''

def brackets_check(s: str = '(2+2)2'):
    open_brackets = 0
    closed_brackets = 0
    for i in s:
        if i == '(':
            open_brackets += 1

        elif i == ')':
            if open_brackets==0:
                return False
            open_brackets -= 1
        
    if open_brackets!=closed_brackets:
        return False
    
    return True



print('Введите строку, а я скажу, правильно ли рассставлены скобки')
s = input('Ваша строка: ')
print(brackets_check(s))