from datetime import datetime
from random import randint
from time import sleep

from characters import Knight, Dragon
from text import Text
from scenario import scenario


class Game:
    def __init__(self):
        self.knight = Knight('Хиро', 100, 50)
        self.dragon = Dragon('Драго', 250, 20)
        self.text = Text()

    def start(self, error=False):
        self.text.clear()
        
        self.text.set_text(scenario['приветствие'])
        self.text.print()
        if error:
            print('Сэр, кажется Вы ошиблись. Попробуйте еще раз')
        choice = input('Напишите ТОЛЬКО цифру: ')
        
        if choice=='1':
            self.combat_scenario()
        elif choice=='2':
            self.stealth_scenario()
        elif choice=='3':
            pass
        else:
            self.start(error=True)

    def render_hp_bar(self):
        self.text.clear()
        bar = self.text.get_hp_bar(self.knight, self.dragon) # Получить бар со здоровьем
        self.text.print(bar)

    def knight_attack(self):
        start_time = datetime.now() # Когда пользователя попросили нажать
        input('Драго ревёт, расправляя крылья! \nНажми [ENTER], чтобы ударить!')
        end_time = datetime.now() # Когда пользователь нажал
        delta = (end_time - start_time)
        delta = delta.seconds + delta.microseconds*10**(-6) # вычисляем разницу в секундах

        damage = self.knight._base_damage - delta*10

        if damage<0: damage = 0

        self.knight.attack(self.dragon, damage)
        
        print(f'Меч Сэра Хиро вспыхнул в воздухе! \nДраго рычит от боли — урон: [{damage}]!')

    def knight_defend(self):
        start_time = datetime.now() # Когда пользователя попросили нажать
        input('Драго вдохнул... пламя уже в его пасти! Нажми [ENTER], чтобы увернуться!')
        end_time = datetime.now() # Когда пользователь нажал
        delta = (end_time - start_time)
        delta = delta.seconds + delta.microseconds*10**(-6) # вычисляем разницу в секундах

        if delta<2:
            print('Сэр Хиро кувыркнулся в сторону — \nпламя пронеслось мимо! Драго раздражён.')
        else:
            self.dragon.attack(self.knight, self.dragon._base_damage)
            print(f'Огонь окутал Сэра Хиро. \nБроня дымится, гордость — тоже. Урон: [{self.dragon._base_damage}].')



    def combat_scenario(self):
        self.text.clear()
        self.text.set_text(scenario['бой_начало'])
        self.text.print()
        input('Чтобы продолжить нажмите [ENTER]')

        while self.knight.isAlive() and self.dragon.isAlive():
            self.render_hp_bar()

            print('\nПриготовьтесь!')
            sleep(randint(1, 10) * 0.25)
            self.knight_attack() # Рыцарь атакует

            
            print('\nПриготовьтесь!')
            sleep(randint(1, 10) * 0.25)
            self.knight_defend()

            sleep(2)


        if not self.knight.isAlive(): # Если хиро проиграл
            print(scenario['поражение_бой'])
            sleep(9999)

        if not self.dragon.isAlive(): # Если Хиро выйграл
            print(scenario['победа_бой'])
            sleep(9999)
    

    def stealth_scenario(self):
        '''Запуск сценария со стелсом'''
        self.text.clear()
        self.text.set_text(scenario['стелс_начало'])
        self.text.print()
        input('Нажмите [ENTER], чтобы начать побег.')

        for i in scenario['стелс_испытания']: 
            # i[0] - Игра говорит что за испытание перед игроком
            # i[1] - Игрок успел выполнить задание
            # i[2] - Игрок НЕ успел выполнить задание

            self.text.clear()
            self.text.set_text(i[0])
            self.text.print()
            start_time = datetime.now() # Когда пользователя попросили нажать
            input()
            end_time = datetime.now() # Когда пользователь нажал
            delta = (end_time - start_time)
            delta = delta.seconds + delta.microseconds*10**(-6) # вычисляем разницу в секундах

            if delta>randint(10, 20)*0.2: # Задержка может быть в рандоме от 2 до 4 секунд
                self.text.clear()
                self.text.set_text(i[2])
                self.text.print()
                sleep(9999)
                break
            self.text.clear()
            self.text.set_text(i[1])
            self.text.print()
            sleep(3)
        
        else: # Если удалось сбежать
            self.text.clear()
            self.text.set_text(scenario['стелс_финал'])
            self.text.print()
            sleep(9999)