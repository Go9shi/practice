s = input().replace(' ', '').lower()
arr = []
for i in s:
    if i not in arr: arr.append(i)

print(' '.join(sorted(arr)))