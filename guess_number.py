import random

# чуть доделать. После 2 попытки показывать больше меньше
def game():
    num = random.randint(1, 100)
    print('Я загадал число от 1 до 100')

    try:
        first_ans = int(input('угадать число: '))
    except:
        print('Толи я дурак, толи ты дурак')
        return

    if first_ans == num: 
        print('Легенда угадывания')    
        return
    
    if num<first_ans: print('Неверно. Число меньше')
    else:  print('Неверно. Число больше')

    try:
        second_ans = int(input('угадать число: '))
    except:
        print('Толи я дурак, толи ты дурак')
        return
    
    if second_ans == num: 
        print('Легенда угадывания')    
        return
    
    if num%2==0: print('Неверно. Число чет')
    else: print('Неверно. Число нечет')

    try:
        tri_ans = int(input('угадать число: '))
    except:
        print('Толи я дурак, толи ты дурак')
        return
    
    if tri_ans == num: 
        print('Легенда угадывания')    
        return
    
    print('Ну ты чет вообще нуб')



game()