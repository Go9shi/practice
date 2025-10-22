from characters import Knight, Dragon
from text import Text
from scenario import scenario


class Game:
    def __init__(self):
        self.knight = Knight('Хиро', 100, 10)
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
            pass
        elif choice=='3':
            pass
        else:
            self.start(error=True)


    def combat_scenario(self):
        self.text.clear()
        self.text.set_text(scenario['бой_начало'])
        input('Чтобы продолжить нажмите [ENTER]')

        while self.knight.isAlive() or self.dragon.isAlive():
            pass

