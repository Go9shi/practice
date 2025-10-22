class Character:
    def __init__(self, name, max_hp, base_damage):
        self.name = name
        self.hp = max_hp
        self._max_hp = max_hp
        self._base_damage = base_damage

    def attack(self, opponent: Character):
        '''Аттаковать кого-либо'''
        opponent.hp -= self._base_damage




class Knight(Character):
    def __init__(self, name, max_hp, base_damage):
        self.name = name
        self.hp = max_hp
        self.intoxication = 0 # Степень опьянения 0-100%
        self._max_hp = max_hp
        self._base_damage = base_damage
    
    def drink(self, intoxication_points):
        '''Выпить алко'''
        if self.intoxication + intoxication_points > 100:
            self.intoxication = 100
        self.intoxication + intoxication_points
        

class Dragon(Character):
    def __init__(self, name, max_hp, base_damage):
        self.name = name
        self.hp = max_hp
        self._max_hp = max_hp
        self._base_damage = base_damage


if __name__ == '__main__':
    hero = Knight('Хиро', 100, 25)
    drago = Dragon('Драго', 250, 25)

    hero.attack(drago)
    print(drago.hp)