start = int(input())
end = int(input())

arr = []
while True:
    i = (input())
    if not i: break
    arr.append(int(i))

res = True
for i in arr:
    if i<start or i>end: res=False

print(res)