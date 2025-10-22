class Character:
    def __init__(self, name, max_hp, base_damage):
        self.name = name
        self.hp = max_hp
        self._max_hp = max_hp
        self._base_damage = base_damage

    def attack(self, opponent: Character):
        opponent.hp -= self._base_damage




class Knight(Character):
    def __init__(self, name, max_hp, base_damage):
        self.name = name
        self.hp = max_hp
        self._max_hp = max_hp
        self._base_damage = base_damage
        self._intoxication = 0 # Степень опьянения 0-100%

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