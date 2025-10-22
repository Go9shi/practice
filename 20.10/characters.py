class Character:
    def __init__(self, name, max_hp, base_damage):
        self.name = name
        self.hp = max_hp
        self._max_hp = max_hp
        self._base_damage = base_damage

    def attack(self, opponent: Character, damage=None):
        '''Аттаковать кого-либо'''
        if damage is None:
            opponent.hp -= self._base_damage
        else:
            opponent.hp -= damage

    def isAlive(self):
        return self.hp > 0




class Knight(Character):
    class Knight(Character):
        def __init__(self, name, max_hp, base_damage):
            super().__init__(name, max_hp, base_damage)  # вызываем родительский __init__
            self.intoxication = 0 # Степень опьянения 0-100%
    
    def drink(self, intoxication_points):
        '''Выпить алко'''
        if self.intoxication + intoxication_points > 100:
            self.intoxication = 100
        self.intoxication += intoxication_points
        

class Dragon(Character):
    def __init__(self, name, max_hp, base_damage):
        super().__init__(name, max_hp, base_damage)


if __name__ == '__main__':
    hero = Knight('Хиро', 100, 25)
    drago = Dragon('Драго', 250, 25)

    hero.attack(drago)
    print(drago.hp)