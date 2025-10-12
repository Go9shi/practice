import random

hods = ['камень', 'ножницы', 'бумага'] # Возможные ходы

# Возвращает кто победил (юзер или машина или ничья)
def check_win(p1:str, p2:str): # p1 - Юзер,  p2 - Машина 
    if p1 == 'камень':
        if p2 == 'бумага':
            return 'p2'
        elif p2 == 'ножницы':
            return 'p1'
        else:
            return 'draw'

    elif p1 == 'ножницы': 
        if p2 == 'камень':
            return 'p2'
        elif p2 == 'бумага':
            return 'p1'
        else:
            return 'draw'
        
    elif p1 == 'бумага': 
        if p2 == 'ножницы':
            return 'p2'
        elif p2 == 'камень':
            return 'p1'
        else:
            return 'draw'
        
# Раунд, возвращает как сходил юзер и машина
def move():
    p1 = input('\nВведите ход (камень, ножницы, бумага): ').lower()
    if p1 not in hods: # Если юзер сходил как-то не так
        print('Ну ты дурак или че. Давай еще раз')
        return move()

    p2 = random.choice(hods) # Машина ходит рандомно
    print(f'Я кинул: {p2}')

    return p1, p2

# Основная функция игры
def game():
    print('Добро пожаловать в игру КНБ! Играем до 3-х побед. Погнали!')
    p1_score = 0 # Кол-во побед юзера
    p2_score = 0 # Кол-во побед машины

    while p1_score<3 and p2_score<3: # Если игра еще не закончена
        print(f'\nТекущий счет:\nМашина:{p2_score}\nИгрок:{p1_score}')

        p1, p2 = move() # Играем раунд
        winner = check_win(p1, p2) # Чекаем кто победил

        if winner=='draw':
            print('Ничья!')
        
        elif winner=='p1':
            print('Ты одолел меня!')
            p1_score += 1
        
        elif winner=='p2':
            print('Я одолел тебя!')
            p2_score += 1
    

    if p1_score==3: # Победа юзера
        print('О неееет, я проиграл')
        print(f'Счет\nМашина:{p2_score}\nИгрок:{p1_score}')
    if p2_score==3: # Победа машины
        print('Хахаха, лопух!')
        print(f'Счет:\nМашина:{p2_score}\nИгрок:{p1_score}')



game()