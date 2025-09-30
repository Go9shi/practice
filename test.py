x = int(input())
y = float(input())
z = int(input())

if x>0:
    print('+'+f'{x}'.zfill(9))
elif x<0:
    print('-'+f'{x}'.zfill(9))
else:
    print(f'{x}'.zfill(10))

y = f'{y:.2f}'
print( '#'*(10-len(str(y))) + str(y) )

z = bin(z)[2:].zfill(16)
res = ''
c = 0
for i in z:
    if c==4: 
        res+='_'
        c=0
    res+=i
    c+=1
print(res)
