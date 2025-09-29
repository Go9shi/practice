def check_winners(scores:list = [20, 48, 52, 38, 36, 13], student_score:int = 9):
    top_1 = 0
    top_2 = 0
    top_3 = 0

    for i in scores:

        if i>top_1:
            top_3 = top_2
            top_2 = top_1
            top_1 = i

        elif i>top_2:
            top_3 = top_2
            top_2 = i

        elif i>top_3:
            top_3 = i
    print([top_1, top_2, top_3])
    result = student_score in [top_1, top_2, top_3]


    if result:
        print('Вы в тройке победителей!')
    else:
        print('Вы не попали в тройку победителей')

check_winners(scores = [20, 48, 52, 38, 36, 13], student_score = 9)
check_winners(scores = [20, 48, 52, 38, 36, 13], student_score = 38)
check_winners(scores = [20, 48, 52, 38, 36, 13], student_score = 48)
check_winners(scores = [20, 48, 52, 38, 36, 13], student_score = 52)