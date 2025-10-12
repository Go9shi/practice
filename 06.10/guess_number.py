import random


def game():
    num = random.randint(1, 100) # Загадываем число
    print('Я загадал число от 1 до 100')

    try:
        first_ans = int(input('угадать число: '))
    except:
        print('Толи я дурак, толи ты дурак') # Юзер ввел НЕ число
        return

    if first_ans == num: # юзер угадал
        print('Легенда угадывания')    
        return
    
    if num<first_ans: print('Неверно. Число меньше')
    else:  print('Неверно. Число больше')





    try:
        second_ans = int(input('угадать число: '))
    except:
        print('Толи я дурак, толи ты дурак') # юзер ввел НЕ число
        return
    
    if second_ans == num: # юзер угадал
        print('Легенда угадывания')    
        return
    
    if num%2==0: print('Неверно. Число чет')
    else: print('Неверно. Число нечет')

    if num<second_ans: print('Также число меньше')
    else:  print('Также число больше')




    try:
        tri_ans = int(input('угадать число: '))
    except:
        print('Толи я дурак, толи ты дурак')
        return
    
    if tri_ans == num: 
        print('Легенда угадывания')    
        return
    
    print(f'Ну ты чет вообще нуб, я загадал {num}')



game()