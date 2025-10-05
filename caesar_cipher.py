
alf_ru = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
alf_en = 'abcdefghijklmnopqrstuvwxyz'

def encrypt(k:int = 3, text:str='hello'):
    text = text.replace(' ', '')
    result = ''
    for i in text:
        if text[0] in alf_ru: 
            alf = alf_ru
            i_index = alf.index(i)
            result += alf[(i_index+k)%33]

        else: 
            alf = alf_en
            i_index = alf.index(i)
            result += alf[(i_index+k)%26]

    return result


def decipher(k:int = 3, text:str='khoor'):
    text = text.replace(' ', '')
    result = ''
    for i in text:
        if text[0] in alf_ru: 
            alf = alf_ru
            i_index = alf.index(i)
            result += alf[(i_index-k)%33]

        else: 
            alf = alf_en
            i_index = alf.index(i)
            result += alf[(i_index-k)%26]

    return result


#print(encrypt(k = 1, text='привет'))
#print(decipher())

while True: 
    mode = int(input("Что хотите сделать?\n1 - Зашифровать \n2 - Расшифровать \nВаш выбор: "))

    if mode!=1 and mode !=2: print('Не понял, давай еще раз')

    k = int(input('Сдвиг: '))
    text = input('Текст: ')
    if mode==1:
        print(f'Результат: {encrypt(k=k, text=text)}')
    elif mode==2:
        print(f'Результат: {decipher(k=k, text=text)}')