'''

Дана строка всевозможных символов. 
Перенести все символы X, где X - произвольный символ, 
в начало/конец строки.

'''

def test():
    user_str = input('Введи строку всевозможных символов: ')
    X = input('Введите произвольный символ: ')\

    print('Куда перенести все эти символы?')
    print('Возможные варианты: \n1. В начало \n2. В конец')

    try:
        mode = int(input('Напишите только цифру: '))
    except:
        print('Ну я же попросил цифру!')
        return

    len_of_X = user_str.count(X)
    user_str = user_str.replace(X, '')

    if mode==1:
        user_str = X * len_of_X + user_str
    elif mode==2:
        user_str = user_str + X * len_of_X
    else:
        print('Надо было или 1 или 2 написать!!!')
        return
    
    print(user_str)
    


test()