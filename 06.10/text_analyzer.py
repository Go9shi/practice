gl = 'уеыаоэяиюё' # гласные
alf = 'йцукенгшщзхъфывапролджэячсмитьбюё' # Весь алфавит

# Анализ текста
def analyzer(text: str ):
    gl_letters = 0 # Кол-во гласных
    total_letters = 0 # Кол-во всех букв
    for i in alf: # Считаем буквы
        total_letters += text.count(i)
        if i in gl: gl_letters+=text.count(i)
    
    negl_letters = total_letters-gl_letters # Кол-во НЕгласных
    space_num = text.count(' ') # Кол-во пробелов
    words_num = len(text.split(' ')) # Кол-во слов

    letters = {} # Счетчик всех встречающихся символов
    for i in text:
        if i in letters:
            letters[i] += 1
        else:
            letters[i] = 1

    # Собираем топ 3 символа
    # в списке 0 элемент - сколько раз встретилось, 1 элемент - сам символ
    top1 = [0, '']
    top2 = [0, '']
    top3 = [0, '']
    for i in letters:
        if letters[i] > top1[0]:
            top3 = top2
            top2 = top1
            top1 = [letters[i], i]

        elif letters[i] > top2[0]:
            top3 = top2
            top2 = [letters[i], i]

        elif letters[i] > top3[0]:
            top3 = [letters[i], i]
    


    # Вывод анализа
    print(f'Количество гласных символов: {gl_letters}')
    print(f'Количество негласных символов: {negl_letters}')
    print(f'Количество пробелов: {space_num}')
    print(f'Топ 3 самых часто встречающихся символов: {top1[1], top2[1], top3[1]}')
    print(f'Количество слов: {words_num}')

    



text = input('Введите текст для анализа: ')
analyzer(text)