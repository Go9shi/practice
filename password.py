import random

num    = '0123456789'
spec   = '!@#$%^&*'
alf_up = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
alf    = 'abcdefghijklmnopqrstuvwxyz'


def generate(len_pass: int = 10, len_spec: int = 2, len_up: int = 3, len_num: int = 2):
    i = (random.sample(alf, (len_pass-len_spec-len_up-len_num) ) + 
         random.sample(spec, len_spec) +
         random.sample(alf_up, len_up) + 
         random.sample(num, len_num))
    
    random.shuffle(i)
    return ''.join(i)

def quiz():
    print('\n\nПривет! Сейчас я помогу тебе сгенерировать самый крутой пароль!')
    print('Подскажи, ты хочешь САМ выставить параметры пароля или доверишься мне?')
    print('1 - Выставить параметры\n2 - Довериться программе')
    mode = int(input('Ваш выбор: '))

    if mode == 2: return (10, 2, 3, 2)

    len_pass = int(input('Хорошо, тогда выбери длину пароля (максимум 30): '))
    len_spec = int(input('Кол-во специальных символов: '))
    len_up   = int(input('Кол-во букв верхнего регистра: '))
    len_num  = int(input('Кол-во цифр: '))

    if (len_pass < (len_spec + len_up + len_num)) or (len_pass>30): raise Exception('Превышена длина пароля')

    return len_pass, len_spec, len_up, len_num


while True:
    try:
        len_pass, len_spec, len_up, len_num = quiz()
    except:
        print('Произошла ошибка! Давайте еще раз')
        continue

    print(f'Ваш пароль: {generate(len_pass, len_spec, len_up, len_num)}')

