s = input().lower()
spec = '!,.?;:#$%^&*(),'
for i in spec:
    s = s.replace(i, '')

words = s.split()
words1 =[]

for w in words:
    if w not in words1: words1.append(w)



for w in words1:
    if len(w)<5: 
        try:
            words1.remove(w)
            continue
        except: continue

    
    c = 0
    for l in w:
        if w.count(l) == 1: 
            c+=1
    if c<4 and s.count(w)>2: 
        try:
            words1.remove(w)
            continue
        except: continue

print(sorted(words1))