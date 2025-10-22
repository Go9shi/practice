from time import sleep
from random import randint, choice
import string
import os

from characters import Dragon, Knight

# Создаём "алфавит" — набор символов, из которых будем выбирать
# Можно добавить кириллицу вручную
cyrillic_lower = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
cyrillic_upper = cyrillic_lower.upper()
alphabet = string.ascii_letters + string.digits + string.punctuation + ' ' + cyrillic_lower + cyrillic_upper


class Text:
    def __init__(self, text=''):
        self.text = text

    def clear(self):
        os.system('cls') # Стирает cmd

    def set_text(self, text):
        self.text = text
    
    def get_toxic_text(self, text=None, intoxication=0):
        '''Получить "пьяный" текст'''
        if text is None:
            text = self.text

        text = [i for i in text]

        len_of_wrong_symbol = int(len(text)/100 * intoxication / 10) # Кол-во неверных символов
        for i in range(len_of_wrong_symbol):
            text[randint(0, len(text)-1)] = alphabet[randint(0, len(alphabet)-1)] # Меняем рандомный символ на другой
        return ''.join(text)
    
    def get_hp_bar(self, knight: Knight, dragon: Dragon):
        '''
        Получить бар с хп героев вида: 
        Сэр Хиро: [██████████] (100/100)  
        Драго:    [█████████████████████████] (250/250)
        '''

        knight_hp = knight.hp
        knight_max_hp = knight._max_hp

        dragon_hp = dragon.hp
        dragon_max_hp = dragon._max_hp

        bar = ''
        painted = int(knight_hp//10) # Закрашенные очки хп хиро
        unpainted = int(knight_max_hp//10 - painted) # Незакрашенные очки хп хиро
        bar += f'\nСэр Хиро: [{ '█'*painted + '_'*unpainted }] ({knight_hp}/{knight_max_hp})'

        painted = int(dragon_hp//10) # Закрашенные очки хп драго
        unpainted = int(dragon_max_hp//10 - painted) # Незакрашенные очки хп драго
        bar += f'\nДраго: [{ '█'*painted + '_'*unpainted }] ({dragon_hp}/{dragon_max_hp})'

        return bar


    def typing(self, text=None, intoxication=0):
        if text is None:
            text = self.text
        
        output = '' # Символы, которые уже вывели
        for i in self.get_toxic_text(text=text, intoxication=intoxication): # Перебираем "пьяный" текст:
            self.clear()
            output += i 
            print(output+'▒')
            sleep(0.01)
        
        self.clear()
        self.print(text, intoxication=intoxication)
    
    def print(self, text=None, intoxication=0):
        if text is None:
            print(self.get_toxic_text(text=self.text, intoxication=intoxication))
        else:
            print(self.get_toxic_text(text=text, intoxication=intoxication))


if __name__ == '__main__':
    text = Text()
    text.set_text(text = 'Сайт рыбатекст поможет дизайнеру, верстальщику, вебмастеру сгенерировать несколько абзацев более менее осмысленного текста рыбы на русском языке, а начинающему оратору отточить навык публичных выступлений в домашних условиях. При создании генератора мы использовали небезизвестный универсальный код речей. Текст генерируется абзацами случайным образом от двух до десяти предложений в абзаце, что позволяет сделать текст более привлекательным и живым для визуально-слухового восприятия.')
    # text.typing()
    
    # text.print()
    text.typing(intoxication=100)