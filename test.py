s = input()
s = s.split()
lens = []
for i in s:
    lens.append(len(i))
print(round( sum(lens) / len(lens), 2))