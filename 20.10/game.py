from characters import Knight, Dragon
from text import Text

class Game:
    def __init__(self):
        self.knight = Knight('Хиро', 100, 10)
        self.dragon = Dragon('Драго', 250, 20)
        self.text = Text()

    def start(self):
        self.text.set_text(f'''
Добро пожаловать, Сэр!

Королевство в беде — как обычно.
Принцесса Джулия похищена (или, по её словам, «временно укрылась от свадебных планов отца»).
Её охраняет {self.dragon.name} — дракон с дурным характером, хорошим вкусом в сокровищах и подозрительно чистыми когтями.

А вы — Сэр {self.knight.name}, последний рыцарь, у которого ещё не сгорели штаны после встречи с огненным зверем.

Что делать?

1. Броситься в бой — слава, честь и, возможно, жареный рыцарь на ужин для {self.dragon.name}.
2. Тайком выкрасть принцессу — если повезёт, она даже не заметит, что вы не её горничная.
3. Забить на всё и отправиться в таверну «У Пьяного Гнома» — там сегодня пиво со скидкой, а друзья уже поют фальшиво.
Выбор за вами, Сэр.
''')
        self.text.print()
        choice = input('Напишите ТОЛЬКО цифру: ')
        
        if choice=='1':
            pass
        elif choice=='2':
            pass
        elif choice=='3':
            pass
        else:
            pass


class Combat:
    pass


class StealthEscape:
    pass


class Bar:
    pass