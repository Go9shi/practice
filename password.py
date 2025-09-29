import random

num = '0123456789'
spec = '!@#$%^&*'
alf_up = 'QWERTYUIOPASDFGHJKLZXCVBNM'

def generate(len_pass: int = 10, len_spec: int = 2, len_up: int = 3, len_num: int = 2):
    pass


print('Привет! Сейчас я помогу тебе сгенерироват самый крутой пароль!')
print('Подскажи, ты хочешь САМ выставить параметры пароля или доверишься мне?')
print('1 - Выставить параметры\n2 - Довериться программе')
mode = int(input('Ваш выбор: '))





'''
Какая нужна длина?
Сколько должно быть цифр?
Сколько спец символов?
Сколько букв верхнего регистра (оставшиеся будут нижнего)
если парматры больше длинны говорим ошибка
'''


'''
i = random.sample(alf_up, 3) + random.sample(num, 3) + random.sample(spec, 2)
random.shuffle(i)
print(''.join(i))
'''