s = input().lower().split()
arr = {}

for i in s:
    if i in arr.keys(): arr[i]+=1
    else: arr[i]=1

m = max(arr.values())
for i in arr:
    if arr[i]==m: print(i, m)