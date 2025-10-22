import os
from time import sleep

class Text:
    def __init__(self, text=''):
        self.intoxication = 0 # Степень опьянения 0 - 100 %
        self.text = text

    def clear(self):
        os.system('cls') # Стирает cmd

    def set_text(self, text):
        self.text = text

    def typing(self):
        output = ''
        for i in self.text:
            self.clear()
            output += i
            print(output+'▒')
            sleep(0.01)
        
        self.clear()
        print(self.text)
    
    def print(self, text=None):
        if text is None:
            print(self.text)
        else:
            print(text)


if __name__ == '__main__':
    text = Text()
    text.set_text(text = 'Сайт рыбатекст поможет дизайнеру, верстальщику, вебмастеру сгенерировать несколько абзацев более менее осмысленного текста рыбы на русском языке, а начинающему оратору отточить навык публичных выступлений в домашних условиях. При создании генератора мы использовали небезизвестный универсальный код речей. Текст генерируется абзацами случайным образом от двух до десяти предложений в абзаце, что позволяет сделать текст более привлекательным и живым для визуально-слухового восприятия.')
    text.typing()
    
    text.print('')