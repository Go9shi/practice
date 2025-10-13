s = input()
s = s.lower()
spec = '!,.?;:#$%^&*(),'
for i in spec:
    s = s.replace(i, '')


words1 =[]
words = s.split()

for w in words:
    if w not in words1: words1.append(w)

arr_de = []

for w in words1:
    if len(w)<5: 
        try:
            arr_de.append(w)
            continue
        except: continue

    
    c = []
    for l in w:
        if l not in c: 
            c+=[l]
    if len(c)<4 or words.count(w)<=2: 
        try:
            arr_de.append(w)
            continue
        except: continue


for i in arr_de:
    words1.remove(i)


for i in sorted(words1): print(i)


# тест